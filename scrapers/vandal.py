import requests
from bs4 import BeautifulSoup
from utils.logger import setup_logger

logger = setup_logger()

URL = "https://vandal.elespanol.com/noticias/videojuegos"

def get_news_vandal():
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "es-ES,es;q=0.9"
    }

    response = requests.get(URL, headers=headers)
    soup = BeautifulSoup(response.text, "lxml")

    logger.info(f"STATUS: {response.status_code}...")  
      
    noticias = []

    links = soup.select("a[href*='/noticia/']")[:10]

    seen = set()

    for a_tag in links:
        link = a_tag.get("href")

        if not link or link in seen:
            continue

        seen.add(link)

        if link and not link.startswith("http"):
            link = "https://vandal.elespanol.com" + link

        # entrar a noticia
        image = None
        title = "Sin titulo"
        try:
            article_res = requests.get(link, headers=headers, timeout=10)
            article_soup = BeautifulSoup(article_res.text, "lxml")

            #TÍTULO REAL desde <h1>
            h1 = article_soup.find("h1")
            title = h1.get_text(strip=True) if h1 else a_tag.get_text(strip=True)

            og_img = article_soup.find("meta", property="og:image")
            if og_img:
                image = og_img.get("content")

        except Exception as e:
            logger.error(f"Error imagen Vandal: {e}")

        noticias.append({
            "title": title,
            "link": link,
            "image": image
        })

        if len(noticias) >= 5:
            break

    return noticias