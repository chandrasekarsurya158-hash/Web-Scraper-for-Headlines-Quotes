"""Scrape public practice quotes from quotes.toscrape.com."""

import json
import time
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


BASE_URL = "https://quotes.toscrape.com"
SELECTORS = {
    "quote": "div.quote",
    "text": "span.text",
    "author": "small.author",
    "tags": "div.tags a.tag",
    "next": "li.next a",
}
HEADERS = {
    "User-Agent": "QuotesToScrapePracticeBot/1.0 (educational scraping project)"
}
REQUEST_TIMEOUT = 10
PAGE_DELAY = 1


def fetch_page(url):
    """Fetch a page, reporting network and HTTP errors to the caller."""
    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
    except requests.RequestException as exc:
        raise RuntimeError("Unable to fetch {}: {}".format(url, exc)) from exc

    return BeautifulSoup(response.text, "html.parser")


def clean_text(element):
    """Return normalized visible text, or an empty string for missing markup."""
    if element is None:
        return ""
    return " ".join(element.get_text(" ", strip=True).split())


def scrape_quotes():
    """Collect quotes from every page linked by the site's Next control."""
    quotes = []
    current_url = BASE_URL

    while current_url:
        soup = fetch_page(current_url)

        for quote_element in soup.select(SELECTORS["quote"]):
            text = clean_text(quote_element.select_one(SELECTORS["text"]))
            author = clean_text(quote_element.select_one(SELECTORS["author"]))
            tags = [
                clean_text(tag)
                for tag in quote_element.select(SELECTORS["tags"])
                if clean_text(tag)
            ]
            quotes.append({"text": text, "author": author, "tags": tags})

        next_link = soup.select_one(SELECTORS["next"])
        next_href = next_link.get("href") if next_link is not None else None
        if not next_href:
            break

        current_url = urljoin(current_url, next_href)
        time.sleep(PAGE_DELAY)

    return quotes


def save_quotes(quotes):
    """Write the scraped records as UTF-8 JSON and readable plain text."""
    output_dir = Path(__file__).resolve().parent
    json_path = output_dir / "quotes.json"
    text_path = output_dir / "quotes.txt"

    with json_path.open("w", encoding="utf-8") as json_file:
        json.dump(quotes, json_file, indent=2, ensure_ascii=False)
        json_file.write("\n")

    with text_path.open("w", encoding="utf-8") as text_file:
        for index, quote in enumerate(quotes, start=1):
            text_file.write("Quote {}: {}\n".format(index, quote["text"]))
            text_file.write("Author: {}\n".format(quote["author"]))
            text_file.write(
                "Tags: {}\n\n".format(", ".join(quote["tags"]) or "None")
            )

    return json_path, text_path


def print_summary(quotes):
    """Print totals and the most frequent author and tag."""
    authors = Counter(quote["author"] for quote in quotes if quote["author"])
    tags = Counter(tag for quote in quotes for tag in quote["tags"])

    print("Total quotes scraped: {}".format(len(quotes)))
    print(
        "Most quoted author: {}".format(
            authors.most_common(1)[0][0] if authors else "N/A"
        )
    )
    print(
        "Most common tag: {}".format(
            tags.most_common(1)[0][0] if tags else "N/A"
        )
    )


def main():
    try:
        quotes = scrape_quotes()
    except RuntimeError as exc:
        raise SystemExit(str(exc))

    json_path, text_path = save_quotes(quotes)
    print_summary(quotes)
    print("Saved JSON to {}".format(json_path))
    print("Saved text to {}".format(text_path))


if __name__ == "__main__":
    main()
