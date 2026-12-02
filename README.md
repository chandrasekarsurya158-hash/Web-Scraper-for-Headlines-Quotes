<<<<<<< HEAD
# Quotes to Scrape project

This project collects public practice quotes from [quotes.toscrape.com](https://quotes.toscrape.com), including each quote's text, author, and tags. It follows the site's pagination and saves the results to `quotes.json` and `quotes.txt`.

## Setup

From this project directory, create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
python -m pip install requests beautifulsoup4
```

## Run

```powershell
python scraper.py
```

The output files are written beside `scraper.py`. The terminal also reports the total quote count, most quoted author, and most common tag.

## Responsible scraping

The target, `quotes.toscrape.com`, is a public practice site intended for learning web scraping. The script sends a descriptive custom `User-Agent`, uses a 10-second request timeout, and waits 1 second between pages. It limits itself to public practice data and does not attempt to access private or authenticated content.
=======
# Web-Scraper-for-Headlines-Quotes
>>>>>>> 10b2c2098c6093f3906bc73e461d0da7dcc3fa84
