import threading
from app.server import app
from app.config import FLASK_PORT
from app.bot import run_bot

def run_flask():
    app.run(host="0.0.0.0", port=FLASK_PORT)

if __name__ == "__main__":
    threading.Thread(target=run_flask, daemon=True).start()
    run_bot()
