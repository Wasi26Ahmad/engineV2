from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List

app = FastAPI()


df = pd.read_csv('path to your dataset')
df.columns = df.columns.str.strip()
df = df.dropna(subset=['Product_Name', 'Category', 'Unit_Price'])
df['Product_Name'] = df['Product_Name'].fillna('Unknown')
df['Category'] = df['Category'].fillna('Unknown')
df['Unit_Price'] = df['Unit_Price'].fillna(0)


df['combined_input'] = "Product name:" + df['Product_Name'] + " " + "Product Category:" + df[
    'Category'] + " " + "Product unit price:" + df['Unit_Price'].astype(str)



def get_top_5_products(query: str) -> List[dict]:
    tfidf = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
    tfidf_matrix = tfidf.fit_transform(df['combined_input'])
    query_tfidf = tfidf.transform([query])

    cosine_sim = cosine_similarity(query_tfidf, tfidf_matrix)
    similar_indices = cosine_sim.argsort()[0][-5:][::-1]

    top_products = df.iloc[similar_indices][['Product_Name', 'Category', 'Unit_Price']]
    top_products['Similarity_Score'] = cosine_sim[0][similar_indices]

    return top_products.to_dict(orient='records')


class QueryRequest(BaseModel):
    query: str


@app.post("/search")
async def search(request: QueryRequest):
    query = request.query.strip()

    if not query:
        raise HTTPException(status_code=400, detail="Query parameter is required")

    results = get_top_5_products(query)
    return results
