import re

PLATFORMS = {
    "nintendo": "Nintendo",
    "switch": "Nintendo",
    "xbox": "Xbox",
    "playstation": "PlayStation",
    "ps5": "PlayStation",
    "ps4": "PlayStation",
    "pc": "PC",
    "steam": "PC"
}


def detect_platform(title):
    title_lower = title.lower()

    for key, value in PLATFORMS.items():
        if key in title_lower:
            return value

    return None

def normalize_news(raw_news, source):
    normalized = []

    for item in raw_news:
        title = item.get("title")
        link = item.get("link")
        image = item.get("image")

        platform = detect_platform(title)

        normalized.append({
            "title": title,
            "link": link,
            "image": image,
            "source": source,
            "platform": platform,
            "published_at": None 
        })

    return normalized