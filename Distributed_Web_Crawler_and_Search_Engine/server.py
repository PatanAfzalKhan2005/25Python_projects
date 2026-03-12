# server.py

from fastapi import FastAPI
from crawler import crawl_website, search_index, get_stats

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Distributed Web Crawler Running"}

@app.get("/crawl")
def crawl(url: str):
    success = crawl_website(url)
    return {"status": "Success" if success else "Failed"}

@app.get("/search")
def search(q: str):
    results = search_index(q)
    return {"results": results}

@app.get("/stats")
def stats():
    return get_stats()