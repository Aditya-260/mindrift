"""Data cleaning and normalization for scraped book data."""

import re
from typing import Any


class DataCleaner:
    """Cleans and normalizes extracted book data."""

    @staticmethod
    def clean_price(price: str) -> str:
        """Extract numeric price, handle currency symbols."""
        if not price:
            return ""
        match = re.search(r"[\d.,]+", price)
        return match.group(0) if match else price.strip()

    @staticmethod
    def clean_availability(availability: str) -> str:
        """Normalize availability text."""
        if not availability:
            return "Unknown"
        text = availability.strip().lower()
        if "in stock" in text:
            return "In stock"
        if "out of stock" in text:
            return "Out of stock"
        return availability.strip() if availability else "Unknown"

    @staticmethod
    def clean_rating(rating: str) -> str:
        """Ensure rating is 1-5 or empty."""
        if not rating:
            return ""
        try:
            val = int(rating)
            return str(val) if 1 <= val <= 5 else ""
        except ValueError:
            return ""

    @staticmethod
    def clean_title(title: str) -> str:
        """Trim and normalize title."""
        return title.strip() if title else ""

    @staticmethod
    def clean_product_url(url: str) -> str:
        """Ensure URL is properly formatted."""
        return url.strip() if url else ""

    def clean_record(self, record: dict[str, Any]) -> dict[str, Any]:
        """Clean a single book record."""
        return {
            "title": self.clean_title(record.get("title", "")),
            "price": self.clean_price(record.get("price", "")),
            "rating": self.clean_rating(record.get("rating", "")),
            "availability": self.clean_availability(record.get("availability", "")),
            "product_url": self.clean_product_url(record.get("product_url", "")),
        }

    def clean_dataset(self, records: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Clean a list of book records."""
        return [self.clean_record(r) for r in records]
