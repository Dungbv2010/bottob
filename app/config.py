import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
DB = os.getenv("DB_PATH", "users.db")
FLASK_PORT = int(os.getenv("FLASK_PORT", 5000))

if not TOKEN:
    raise RuntimeError("❌ BOT_TOKEN chưa được set")
