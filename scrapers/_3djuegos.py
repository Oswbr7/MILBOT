from urllib import response

import requests
from bs4 import BeautifulSoup
from utils.logger import setup_logger

logger = setup_logger()

URL = "https://www.3djuegos.com/noticias"

def get_news_3djuegos():
    try:
        headers = {
            "User-Agent": "Mozilla/5.0",
            "Accept-Language": "es-ES,es;q=0.9"
        }

        response = requests.get(URL, headers=headers)
        soup = BeautifulSoup(response.text, "lxml")

        logger.info(f"STATUS: {response.status_code}...")        

        noticias = []

        articles = soup.select("h2 a")[:5]

        for a_tag in articles:
            title = a_tag.get_text(strip=True)
            link = a_tag.get("href")

            if link and not link.startswith("http"):
                link = "https://www.3djuegos.com" + link

            image = None

            try:
                article_res = requests.get(link, headers=headers, timeout=5)
                article_soup = BeautifulSoup(article_res.text, "lxml")

                og_img = article_soup.find("meta", property="og:image")
                if og_img:
                    image = og_img.get("content")

            except Exception as e:
                print("Error fetching 3dj image:", e)

            noticias.append({
                "title": title,
                "link": link,
                "image": image
            })

    except Exception as e:
        print("Error fetching news:", e)
        return []

    return noticias