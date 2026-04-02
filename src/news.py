import requests
import os

def get_news(query):
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": query,
        "apiKey": os.getenv("NEWS_API_KEY"),
        "sortBy": "publishedAt",
        "language": "en",
        "pageSize": 5
    }

    res = requests.get(url, params=params)
    articles = res.json().get("articles", [])

    return "\n".join([
        a["title"] + ": " + (a["description"] or "")
        for a in articles
    ])