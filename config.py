import os

TOKEN = os.environ.get("BOT_TOKEN", "")
# FadeHost keeps files in /data between deploys. DATABASE_URL can override this.
db_url = os.environ.get("DATABASE_URL", "sqlite:////data/randomgod.db")
channel = os.environ.get("CHANNEL", "")
