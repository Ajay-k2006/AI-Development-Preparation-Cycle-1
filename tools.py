from ddgs import DDGS
import requests


def search(query):
    try:
        results = list(DDGS().text(query, max_results=3))
        return results
    except Exception as e:
        return [{"error": "Search failed: " + str(e)}]


def fetch(url):
    try:
        r = requests.get(
            url,
            timeout=5,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        r.raise_for_status()

        return r.text[:5000]

    except Exception as e:
        return "Fetch failed: " + str(e)