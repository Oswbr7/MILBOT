import logging
import os
from logging.handlers import RotatingFileHandler

def setup_logger():
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger("news_bot")
    logger.setLevel(logging.INFO)

    # evitar duplicados
    if logger.handlers:
        return logger

    # # archivo
    file_handler = RotatingFileHandler(
        "logs/bot.log",
        maxBytes=1_000_000,   
        backupCount=3,        # guarda 3 archivos viejos
        encoding="utf-8"
    )
    file_handler.setLevel(logging.INFO)

    # consola
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # formato
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger