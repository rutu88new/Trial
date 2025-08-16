import os
from pyrogram import Client, filters, types
from handlers.commands import start_handler
from handlers.messages import text_handler, button_handler
from utils.helpers import setup_logging

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
API_ID = int(os.getenv('API_ID'))
API_HASH = os.getenv('API_HASH')

# Setup logging
setup_logging()

# Initialize bot
app = Client('BeatGrab', bot_token=BOT_TOKEN, api_id=API_ID, api_hash=API_HASH)

# Command handlers
app.add_handler(filters.command('start') & filters.private, start_handler)

# Text message handler
app.add_handler(filters.text & filters.private, text_handler)

# Callback query handler (inline buttons)
app.add_handler(types.CallbackQueryHandler(button_handler))

print("[INFO] BeatGrab Bot is running...")
app.run()