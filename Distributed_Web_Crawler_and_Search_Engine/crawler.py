# crawler.py

import requests
from bs4 import BeautifulSoup
import threading

INDEX = {}
lock = threading.Lock()

def crawl_website(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(
            url,
            headers=headers,
            timeout=5,
            verify=False
        )

        soup = BeautifulSoup(response.text, "html.parser")

        for script in soup(["script", "style"]):
            script.extract()

        text = soup.get_text().lower()
        words = text.split()

        with lock:
            for word in words:
                word = word.strip(".,!?()[]{}<>\"'")
                if word:
                    if word not in INDEX:
                        INDEX[word] = []
                    if url not in INDEX[word]:
                        INDEX[word].append(url)

        return True

    except Exception as e:
        print("Crawler Error:", e)
        return False


def search_index(query):
    return INDEX.get(query.lower(), [])


def get_stats():
    total_pages = len(set(url for urls in INDEX.values() for url in urls))
    total_words = len(INDEX)
    return {"pages": total_pages, "words": total_words}