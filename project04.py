import requests
from bs4 import BeautifulSoup
import json

URL = "https://quotes.toscrape.com/"


def scrape_quotes():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        quotes_data = []

        quotes = soup.find_all("div", class_="quote")

        for quote in quotes:
            text = quote.find("span", class_="text").get_text(strip=True)
            author = quote.find("small", class_="author").get_text(strip=True)

            tags = quote.find_all("a", class_="tag")
            tag_names = [tag.get_text(strip=True) for tag in tags]

            quotes_data.append({
                "quote": text,
                "author": author,
                "tags": tag_names
            })

        return quotes_data

    except requests.exceptions.RequestException as e:
        print("Error fetching website:", e)
        return None


def save_quotes(quotes_data):
    if not quotes_data:
        print("No quotes to save.")
        return

    # Save as JSON
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(quotes_data, file, indent=4, ensure_ascii=False)

    # Save as text
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for item in quotes_data:
            file.write("Quote: " + item["quote"] + "\n")
            file.write("Author: " + item["author"] + "\n")
            file.write("Tags: " + ", ".join(item["tags"]) + "\n")
            file.write("-" * 50 + "\n")

    print("Quotes saved successfully!")
    print("Files created: quotes.json and quotes.txt")


def main():
    print("===== WEB SCRAPER FOR QUOTES =====")

    quotes_data = scrape_quotes()

    if quotes_data is not None:
        print(f"\nTotal quotes extracted: {len(quotes_data)}")

        for item in quotes_data:
            print("\nQuote:", item["quote"])
            print("Author:", item["author"])
            print("Tags:", ", ".join(item["tags"]))

        save_quotes(quotes_data)


if __name__ == "__main__":
    main()