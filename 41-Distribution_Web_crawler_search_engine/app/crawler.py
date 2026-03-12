from collections import deque
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

from app.database import save_page


class WebCrawler:
    def __init__(self, start_url: str, max_pages: int = 10):
        self.start_url = start_url
        self.max_pages = max_pages
        self.visited = set()
        self.queue = deque([start_url])

    @staticmethod
    def is_valid_url(url: str) -> bool:
        parsed = urlparse(url)
        return bool(parsed.scheme) and bool(parsed.netloc)

    @staticmethod
    def parse_html(html: str):
        """Extract visible text and links from HTML."""
        soup = BeautifulSoup(html, "html.parser")
        text = soup.get_text(separator=" ", strip=True)
        links = [tag["href"] for tag in soup.find_all("a", href=True)]
        return text, links

    def crawl(self):
        """Run breadth-first crawl up to max_pages and store content."""
        indexed_count = 0

        while self.queue and indexed_count < self.max_pages:
            current_url = self.queue.popleft()

            if current_url in self.visited:
                continue

            try:
                response = requests.get(current_url, timeout=8)
                response.raise_for_status()

                text, links = self.parse_html(response.text)
                save_page(current_url, text)

                self.visited.add(current_url)
                indexed_count += 1

                for link in links:
                    normalized = urljoin(current_url, link)
                    if self.is_valid_url(normalized) and normalized not in self.visited:
                        self.queue.append(normalized)

            except requests.RequestException:
                # Skip URLs that fail and continue crawling remaining queue.
                self.visited.add(current_url)
                continue

        return indexed_count
