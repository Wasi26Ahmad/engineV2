from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv('/content/new.csv')

df.columns = df.columns.str.strip()

df = df.dropna(subset=['Product_Name', 'Catagory', 'Unit_Price'])

df['Product_Name'] = df['Product_Name'].fillna('Unknown')
df['Category'] = df['Catagory'].fillna('Unknown')
df['Unit_Price'] = df['Unit_Price'].fillna(0)

df['combined_input'] = "Product name:"+df['Product_Name'] + " " +"Product Catagory:"+ df['Catagory'] + " " +"Product unit price:"+ df['Unit_Price'].astype(str)
def get_top_5_products(query):
    tfidf = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
    tfidf_matrix = tfidf.fit_transform(df['combined_input'])
    query_tfidf = tfidf.transform([query])

    cosine_sim = cosine_similarity(query_tfidf, tfidf_matrix)
    similar_indices = cosine_sim.argsort()[0][-5:][::-1]

    top_products = df.iloc[similar_indices][['Product_Name', 'Category', 'Unit_Price']]
    top_products['Similarity_Score'] = cosine_sim[0][similar_indices]

    return top_products

user_query = input("Enter the product name you are searching for (e.g., Diet Coke): ")

top_5_products = get_top_5_products(user_query)
print(f"Top 5 products matching your query '{user_query}':")
print(top_5_products)