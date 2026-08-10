"""
InstaBot - Automação com selenium + Instabot
Autenticação segura via arquivo .env

"""

import os
import time
import random
import logging
from datetime import datetime
from dotenv import load_dotenv
from instabot import Bot

# Carrega todas variáveis do .env
load_dotenv()

USERNAME = os.getenv("INSTAGRAM_USERNAME")
PASSWORD = os.getenv("INSTAGRAM_PASSWORD")

MAX_LIKES      = int(os.getenv("MAX_LIKES_PER_HOUR",    20))
MAX_FOLLOWS    = int(os.getenv("MAX_FOLLOWS_PER_HOUR",  10))
MAX_COMMENTS   = int(os.getenv("MAX_COMMENTS_PER_HOUR",  5))
DELAY          = int(os.getenv("DELAY_BETWEEN_ACTIONS", 30))

START_HOUR     = int(os.getenv("START_HOUR",  8))
END_HOUR       = int(os.getenv("END_HOUR",   22))
ACTIVE_DAYS    = [int(d) for d in os.getenv("ACTIVE_DAYS", "0,1,2,3,4").split(",")]

HASHTAGS       = [h.strip() for h in os.getenv("TARGET_HASHTAGS", "").split(",") if h.strip()]
COMPETITORS    = [c.strip() for c in os.getenv("COMPETITOR_ACCOUNTS", "").split(",") if c.strip()]

ENABLE_LIKES   = os.getenv("ENABLE_LIKES",   "true").lower() == "true"
ENABLE_FOLLOWS = os.getenv("ENABLE_FOLLOWS", "true").lower() == "true"
ENABLE_COMMENTS= os.getenv("ENABLE_COMMENTS","true").lower() == "true"
ENABLE_UNFOLLOW= os.getenv("ENABLE_UNFOLLOW","false").lower() == "true"

# --- Comentários pré-definidos

COMMENT_TEMPLATES = [
    "Que foto incrível! 🔥",
    "Amei demais! 😍",
    "Conteúdo perfeito! 👏",
    "Muito lindo isso! ✨",
    "Sensacional! 🙌",
    "Que talento! 💯",
    "Perfeito! Continue assim 🚀",
]

# ── Logging ──────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("bot.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger("InstagramBot")
 
 