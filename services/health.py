import time

health_state = {
    "last_run": None,
    "last_success": None,
    "last_error": None,
    "last_news_count": 0
}


def update_run():
    health_state["last_run"] = time.strftime("%Y-%m-%d %H:%M:%S")


def update_success(count):
    health_state["last_success"] = time.strftime("%Y-%m-%d %H:%M:%S")
    health_state["last_news_count"] = count
    health_state["last_error"] = None


def update_error(error):
    health_state["last_error"] = str(error)


def get_health():
    return health_state

def check_db():
    try:
        from database.db import get_connection
        conn = get_connection()
        conn.execute("SELECT 1")
        conn.close()
        return "OK"
    except:
        return "ERROR"