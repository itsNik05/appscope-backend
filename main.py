from fastapi import FastAPI
from gplay_scraper import GPlayScraper

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AppScope API Running"}

@app.get("/top-apps")
def get_top_apps(collection: str, category: str = None, count: int = 50, country: str = "us"):
    scraper = GPlayScraper(http_client="curl_cffi")

    kwargs = {
        "collection": collection,
        "count": count,
        "country": country,
        "lang": "en"
    }

    if category:
        kwargs["category"] = category

    results = scraper.list_analyze(**kwargs)

    apps = []

    for idx, result in enumerate(results[:count], 1):
        apps.append({
            "rank": idx,
            "name": result.get("title"),
            "appId": result.get("appId"),
            "developer": result.get("developer"),
            "rating": result.get("score"),
            "installs": result.get("installs"),
            "price": result.get("price"),
            "url": result.get("url")
        })

    return apps