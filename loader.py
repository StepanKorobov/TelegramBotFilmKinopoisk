from loguru import logger

from telebot import TeleBot, apihelper
from telebot.storage import StateMemoryStorage

from config_data.config import (
    BOT_TOKEN,
    PROXY_TYPE,
    PROXY_USERNAME,
    PROXY_PASSWORD,
    PROXY_IP,
    PROXY_PORT,
)

if all([PROXY_TYPE, PROXY_USERNAME, PROXY_PASSWORD, PROXY_IP, PROXY_PORT]):
    proxy_url = f"{PROXY_TYPE}://{PROXY_USERNAME}:{PROXY_PASSWORD}@{PROXY_IP}:{PROXY_PORT}"

    apihelper.proxy = {
        'https': proxy_url,
        'http': proxy_url
    }

    logger.info("proxy is set up")

storage = StateMemoryStorage()
bot = TeleBot(token=BOT_TOKEN, state_storage=storage)
