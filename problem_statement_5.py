
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed


URLS = [
    "https://example.com",
    "https://httpbin.org/html",
    "https://www.python.org"
]


def scrape_page(url):
    try:
        response = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.get_text(strip=True) if soup.title else "No title found"
        headings = [
            heading.get_text(" ", strip=True)
            for heading in soup.find_all(["h1", "h2"])
        ]

        return {
            "url": url,
            "title": title,
            "headings": headings,
            "status": "Success"
        }

    except requests.RequestException as error:
        return {
            "url": url,
            "title": "",
            "headings": [],
            "status": f"Failed: {error}"
        }


def main():
    print("Starting threaded web scraper...\n")

    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [
            executor.submit(scrape_page, url)
            for url in URLS
        ]

        for future in as_completed(futures):
            result = future.result()

            print(f"URL: {result['url']}")
            print(f"Status: {result['status']}")

            if result["status"] == "Success":
                print(f"Title: {result['title']}")
                print("Headings:", result["headings"])

            print("-" * 50)


if __name__ == "__main__":
    main()
