
import os
import sys
from datetime import date

project = "Context-Aware Product Search"
author = "Your Name"
copyright = f"{date.today().year}, {author}"
release = "1.0.0"

sys.path.insert(0, os.path.abspath("../.."))  # add package root

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx.ext.autosectionlabel",
    "sphinx.ext.todo",
    "sphinx.ext.mathjax",
]
napoleon_google_docstring = True
napoleon_numpy_docstring = False
templates_path = ["_templates"]
exclude_patterns = []

# Theme (falls back to classic if not installed)
html_theme = "classic"
html_static_path = ["_static"]
html_title = "Context-Aware Product Search"
html_logo = None

# Autodoc options
autodoc_member_order = "bysource"
autodoc_typehints = "description"
