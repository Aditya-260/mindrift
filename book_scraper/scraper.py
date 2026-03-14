"""Web scraper for BooksToScrape - HTTP requests, HTML parsing, pagination."""

import time
from typing import Generator
import requests
from bs4 import BeautifulSoup


BASE_URL = "http://books.toscrape.com"
CATALOGUE_URL = f"{BASE_URL}/catalogue"
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


class BookScraper:
    """Scrapes book data from BooksToScrape with pagination support."""

    def __init__(self, base_url: str = BASE_URL, delay: float = 0.5):
        self.base_url = base_url.rstrip("/")
        self.catalogue_url = f"{self.base_url}/catalogue"
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "BookScraper/1.0"})
        self.delay = delay

    def _get_page(self, url: str) -> BeautifulSoup | None:
        """Fetch a page and return parsed BeautifulSoup object."""
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            return BeautifulSoup(response.text, "html.parser")
        except requests.HTTPError as e:
            # 404 is expected when pagination reaches the end
            if e.response is not None and e.response.status_code == 404:
                return None
            print(f"Error fetching {url}: {e}")
            return None
        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None

    def _extract_book_from_listing(self, article) -> dict | None:
        """Extract book data from a product_pod article element."""
        try:
            title_elem = article.select_one("h3 a")
            title = title_elem.get("title", "").strip() if title_elem else ""
            product_url = ""
            if title_elem and title_elem.get("href"):
                href = title_elem["href"]
                if href.startswith("../../"):
                    product_url = f"{self.base_url}/catalogue/{href.replace('../../', '')}"
                elif href.startswith("../"):
                    product_url = f"{self.catalogue_url}/{href.replace('../', '')}"
                else:
                    product_url = f"{self.catalogue_url}/{href}"

            price_elem = article.select_one(".price_color")
            price = price_elem.get_text(strip=True) if price_elem else ""

            rating = ""
            rating_elem = article.select_one("p[class*='star-rating']")
            if rating_elem:
                classes = rating_elem.get("class", [])
                for c in classes:
                    if c in RATING_MAP:
                        rating = str(RATING_MAP[c])
                        break

            availability_elem = article.select_one(".instock.availability")
            availability = (
                availability_elem.get_text(strip=True) if availability_elem else ""
            )

            return {
                "title": title,
                "price": price,
                "rating": rating,
                "availability": availability,
                "product_url": product_url,
            }
        except Exception as e:
            print(f"Error extracting book: {e}")
            return None

    def scrape_page(self, page_num: int) -> list[dict]:
        """Scrape a single catalogue page. Uses page-N.html for all pages."""
        url = f"{self.catalogue_url}/page-{page_num}.html"

        soup = self._get_page(url)
        if not soup:
            return []

        books = []
        articles = soup.select("article.product_pod")
        for article in articles:
            book = self._extract_book_from_listing(article)
            if book:
                books.append(book)

        return books

    def scrape_all(
        self, max_pages: int | None = None
    ) -> Generator[dict, None, None]:
        """
        Scrape all pages, yielding books one at a time.
        If max_pages is set, stop after that many pages.
        """
        page_num = 1

        while True:
            books = self.scrape_page(page_num)
            if not books:
                break

            for book in books:
                yield book

            if max_pages and page_num >= max_pages:
                break

            page_num += 1
            time.sleep(self.delay)
