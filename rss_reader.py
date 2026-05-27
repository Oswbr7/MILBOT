import feedparser
import requests
from utils.http import create_session
from utils.logger import setup_logger

logger = setup_logger()

# RSS_URL = "https://www.gamespot.com/feeds/mashup/"
RSS_URL = "https://www.gamespot.com/feeds/game-news/"

def extract_image(entry):
    # 1. media_content (mejor opción)
    if "media_content" in entry:
        media = entry.media_content
        if media and len(media) > 0:
            return media[0].get("url")

    # 2. media_thumbnail
    if "media_thumbnail" in entry:
        media = entry.media_thumbnail
        if media and len(media) > 0:
            return media[0].get("url")

    # 3. buscar en links tipo imagen
    if "links" in entry:
        for link in entry.links:
            if link.get("type", "").startswith("image"):
                return link.get("href")

    return None

def get_latest_news():
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
            "Referer": "https://www.google.com/"
        }

        #session = requests.Session()
        session = create_session()
        #session.trust_env = False

        #response = session.get(RSS_URL, headers=headers, timeout=10)
        response = session.get(
            RSS_URL,
            headers=headers,
            timeout=10
        )

        logger.info(f"STATUS: {response.status_code}...")

        if response.status_code != 200:
            return []

        feed = feedparser.parse(response.text)

        noticias = []

        for entry in feed.entries[:5]:
            image = extract_image(entry)
            
            noticias.append({
                "title": entry.title,
                "link": entry.link,
                "image": image
            })

        return noticias

    except Exception as e:
        print("Error GameSpot:", e)
        return []