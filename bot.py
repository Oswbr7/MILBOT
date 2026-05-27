import discord
import os

from dotenv import load_dotenv
from news_engine import get_news
from database.db import init_db
from discord.ext import tasks
from utils.logger import setup_logger
from services.health import check_db, update_run, update_success, update_error, get_health
from database.db import get_keywords, add_keyword, remove_keyword


logger = setup_logger()
load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN") or os.getenv("TOKEN")
if TOKEN:
    TOKEN = TOKEN.strip().strip('"').strip("'")

CHANNEL_ID = os.getenv("CHANNEL_ID")
if CHANNEL_ID is None:
    raise SystemExit("CHANNEL_ID missing from environment")

if not TOKEN:
    raise SystemExit("Discord bot token missing from environment. Set DISCORD_TOKEN or TOKEN in .env")

logger.info("Discord token loaded, starting bot")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

CHANNEL = None


@client.event
async def on_ready():
    
    init_db()
    logger.info(f"Bot conectado como {client.user}")
    if not news_loop.is_running():
        news_loop.start()

@tasks.loop(hours=2)  # frecuencia hours=12
async def news_loop():
    global CHANNEL

    update_run()

    try:
        if CHANNEL is None:
            CHANNEL = await client.fetch_channel(CHANNEL_ID)

        logger.info("Buscando noticias...")

        noticias = get_news()

        if not noticias:
            logger.info("No hay noticias nuevas")
            return

        for noticia in noticias:
            embed = discord.Embed(
                title=noticia["title"],
                url=noticia["link"],
                description=f"📰 {noticia['source']} | {noticia['platform'] or 'General'}",
                color=0x5865F2
            )

            # Imagen grande
            if noticia.get("image"):
                embed.set_image(url=noticia["image"])

            # Thumbnail opcional (logo)
            embed.set_thumbnail(url="https://yt3.googleusercontent.com/ljd9qNJ5QNb1_SH-IIxV5OayYS9HqrW8isrVtWU5_PQqj72B_nYb4mCTlJMfjvd3gf-VjkiE=s900-c-k-c0x00ffffff-no-rj")

            embed.set_footer(text="Gaming News Bot - developed by Silvermind_9")

            await CHANNEL.send(embed=embed)

            update_success(len(noticias))
            logger.info("Noticias enviadas correctamente")
    except Exception as e:
        update_error(str(e))
        logger.error(f"Error en news_loop: {e}")

@news_loop.before_loop
async def before_news_loop():
    await client.wait_until_ready()
    logger.info("Bot listo, iniciando scheduler...")

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    
    content = message.content.lower()

    if content == "!status":
        health = get_health()

        embed = discord.Embed(
            title="📊 Estado del Bot",
            color=0x00ffcc
        )

        embed.add_field(name="🟢 Última ejecución", value=str(health["last_run"]), inline=False)
        embed.add_field(name="✅ Último éxito", value=str(health["last_success"]), inline=False)
        embed.add_field(name="📰 Noticias enviadas", value=str(health["last_news_count"]), inline=False)
        embed.add_field(name="🗄️ DB Status", value=check_db(), inline=False)

        if health["last_error"]:
            embed.add_field(name="❌ Último error", value=health["last_error"][:200], inline=False)
        else:
            embed.add_field(name="❌ Último error", value="Ninguno", inline=False)

        embed.set_footer(text="Gaming News Bot")

        await message.channel.send(embed=embed)
    elif content == "!keywords":
        kws = get_keywords()

        if not kws:
            await message.channel.send("⚠️ No hay keywords configuradas")
            return

        await message.channel.send(
            "🔑 Keywords:\n" + "\n".join(f"- {k}" for k in kws)
        )

    elif content.startswith("!addkeyword"):
        kw = content.replace("!addkeyword ", "").strip()

        if not kw:
            await message.channel.send("⚠️ Escribe una keyword válida")
            return

        if add_keyword(kw):
            await message.channel.send(f"✅ Keyword agregada: {kw}")
        else:
            await message.channel.send(f"⚠️ Ya existe: {kw}")

    elif content.startswith("!removekeyword"):
        kw = content.replace("!removekeyword ", "").strip()

        if remove_keyword(kw):
            await message.channel.send(f"🗑️ Keyword eliminada: {kw}")
        else:
            await message.channel.send(f"⚠️ No existe: {kw}")

client.run(TOKEN)