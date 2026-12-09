# Web Scraper for Headlines & Quotes

## Project Description
This is a Python-based web scraping application that extracts quotes, author names, and tags from Quotes to Scrape website.

The extracted information is stored in JSON and text files.

## Features
- Fetch website content using HTTP requests.
- Extract quotes using BeautifulSoup.
- Collect author names and tags.
- Scrape multiple pages automatically.
- Save data in JSON format.
- Save data in readable text format.
- Display scraping statistics.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON

## Website Used
https://quotes.toscrape.com/

This website is designed for practicing web scraping.

## Project Structure
```text
Web_Scraper_Headlines_Quotes/
│
├── scraper.py
├── quotes.json
├── quotes.txt
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install requests beautifulsoup4
```

## How to Run

```bash
python scraper.py
```

## Output
- Total Quotes: 100
- Most Quoted Author: Albert Einstein
- Most Common Tag: love

## Learning Outcomes
- HTTP request handling.
- HTML parsing.
- Web data extraction.
- JSON file handling.
- Error handling.
- Python libraries.

## Conclusion
This project demonstrates how Python can be used to extract and organize website data using Requests and BeautifulSoup.