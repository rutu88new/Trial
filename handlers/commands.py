from pyrogram import types

def start_handler(client, message: types.Message):
    start_text = (
        "🎧 **Welcome to BeatGrab!**\n"
        "⚡ Free & fast MP3 downloads with proper metadata and thumbnails.\n"
        "🎵 Just type a song name below to get started!\n"
        "🛠️ DM @ritvikcodes for help, feedback, or promotions."
    )
    message.reply_text(start_text, parse_mode='markdown')