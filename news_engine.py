import time

from rss_reader import get_latest_news
from scrapers.vandal import get_news_vandal
from scrapers._3djuegos import get_news_3djuegos
from database.db import is_news_saved, save_news, get_keywords
from services.normalizer import normalize_news
from utils import logger
from utils.logger import setup_logger

logger = setup_logger()


def contains_keyword(title):
    keywords = get_keywords()

    if not keywords:
        return True  #si no hay keywords, deja pasar todo

    title_lower = title.lower()
    return any(k in title_lower for k in keywords)


def fetch_all_news():
    noticias = []

    sources = [
        ("GameSpot", get_latest_news),
        ("Vandal", get_news_vandal),
        ("3DJuegos", get_news_3djuegos)
    ]

    for name, func in sources:
        try:
            logger.info(f"Fetching {name}...")
            data = func()
            normalized = normalize_news(data, name)
            noticias.extend(normalized)
        except Exception as e:
            logger.error(f"Error en {name}: {e}")

        time.sleep(1)  # evita parecer bot agresivo

    return noticias


def filter_news(noticias):
    filtradas = []

    for noticia in noticias:
        title = noticia["title"]
        link = noticia["link"]

        # evitar duplicados en BD
        if is_news_saved(link):
            continue

        # filtrar por keywords
        if not contains_keyword(title):
            continue

        # seen_links.add(link)
        save_news(noticia)
        filtradas.append(noticia)

    return filtradas


def get_news():
    noticias = fetch_all_news()
    noticias_filtradas = filter_news(noticias)

    logger.info(f"Noticias finales: {len(noticias_filtradas)}")

    return noticias_filtradas