# 🎮 Gaming News Discord Bot

A Discord bot that automatically fetches and posts the latest gaming news from multiple sources based on customizable keywords.

---

## 🚀 Features

* 📰 Multi-source news aggregation:

  * GameSpot (RSS)
  * Vandal (scraping)
  * 3DJuegos (scraping)

* 🔍 Keyword filtering (dynamic via Discord commands)

* 💾 Persistent storage with SQLite

* ⏱️ Scheduled execution (automatic news checks)

* 📊 Health monitoring (`!status` command)

* 🧠 Smart normalization:

  * Source detection
  * Platform classification (PC, Xbox, PlayStation, Nintendo)

* 🎨 Rich Discord embeds with images

* 🪵 Professional logging system with rotation

---

## 🤖 Commands

| Command                 | Description            |
| ----------------------- | ---------------------- |
| `!status`               | Show bot health status |
| `!keywords`             | List current keywords  |
| `!addkeyword <word>`    | Add a keyword          |
| `!removekeyword <word>` | Remove a keyword       |

---

## 🧱 Tech Stack

* Python
* discord.py
* SQLite
* BeautifulSoup (web scraping)
* Feedparser (RSS)
* Logging (Rotating logs)

---

## ⚙️ Setup

### 1. Clone repository

```bash
git clone <your-repo>
cd <your-project>
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set environment variable

```bash
export DISCORD_TOKEN="your_token"
```

### 5. Run bot

```bash
python bot.py
```

---

## 🐳 Docker

```bash
docker build -t news-bot .
docker run -d -e DISCORD_TOKEN=your_token news-bot
```

---

## 📁 Project Structure

```
bot/
├── bot.py
├── news_engine.py
├── services/
│   ├── normalizer.py
│   ├── health.py
├── scrapers/
│   ├── vandal.py
│   ├── _3djuegos.py
├── database/
│   └── db.py
├── utils/
│   └── logger.py
├── data/
│   └── news.db
├── logs/
│   └── bot.log
```

---

## 📌 Notes

* Keywords are stored in SQLite and can be modified in real-time
* Logs are automatically rotated to prevent excessive disk usage
* The bot is designed to be lightweight and self-contained

---

## 🧠 Future Improvements

* AI-based news summarization
* Async scraping for performance
* Web dashboard (optional)
* Multi-server support

---

## 📄 License

MIT
