import requests
import json
import time
from bs4 import BeautifulSoup
from collections import Counter
from urllib.parse import urljoin

BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "StudentLearningProject/1.0"
}


# Fetch and extract quotes
def scrape_quotes():
    url = BASE_URL
    all_quotes = []

    while url:
        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            quote_elements = soup.select("div.quote")

            for item in quote_elements:

                text_element = item.select_one("span.text")
                author_element = item.select_one("small.author")

                if text_element and author_element:

                    quote_data = {
                        "text": text_element.get_text(strip=True),
                        "author": author_element.get_text(strip=True),
                        "tags": [
                            tag.get_text(strip=True)
                            for tag in item.select("a.tag")
                        ]
                    }

                    all_quotes.append(quote_data)

            print("Scraped:", url)

            next_page = soup.select_one("li.next a")

            if next_page:
                url = urljoin(url, next_page["href"])
                time.sleep(1)
            else:
                url = None

        except requests.exceptions.RequestException as error:
            print("Website connection error:", error)
            break

    return all_quotes


# Save quotes as JSON
def save_json(quotes):
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(quotes, file, indent=2, ensure_ascii=False)

    print("Quotes saved to quotes.json")


# Save quotes as text
def save_text(quotes):
    with open("quotes.txt", "w", encoding="utf-8") as file:

        for index, quote in enumerate(quotes, start=1):
            file.write(f"Quote {index}\n")
            file.write(f"Text: {quote['text']}\n")
            file.write(f"Author: {quote['author']}\n")
            file.write(f"Tags: {', '.join(quote['tags'])}\n")
            file.write("-" * 50 + "\n")

    print("Quotes saved to quotes.txt")


# Display summary
def display_summary(quotes):
    if not quotes:
        print("No quotes found!")
        return

    authors = Counter(q["author"] for q in quotes)

    all_tags = []

    for quote in quotes:
        all_tags.extend(quote["tags"])

    common_author = authors.most_common(1)[0]
    common_tag = Counter(all_tags).most_common(1)

    print("\n===== SCRAPING SUMMARY =====")
    print("Total Quotes:", len(quotes))
    print("Most Quoted Author:", common_author[0])
    print("Most Common Tag:", common_tag[0][0] if common_tag else "None")


# Main function
def main():
    print("===== WEB SCRAPER FOR QUOTES =====")

    quotes = scrape_quotes()

    if quotes:
        save_json(quotes)
        save_text(quotes)
        display_summary(quotes)
    else:
        print("No quotes were collected.")


if __name__ == "__main__":
    main()