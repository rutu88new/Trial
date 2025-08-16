# BeatGrab Telegram Bot

## Features
- Search & download MP3 songs directly from Telegram.
- Correct metadata (title, album, artist) and album cover.
- Inline buttons for easy navigation and download.
- Handles search refinement and errors gracefully.

## Setup Instructions
1. Clone the repo and navigate to the folder:
   ```bash
   git clone <repo-url>
   cd BeatGrab
   ```
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   venv\Scripts\activate   # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set environment variables in a `.env` file:
   ```env
   BOT_TOKEN=your_telegram_bot_token
   API_ID=your_api_id
   API_HASH=your_api_hash
   ```
5. Run the bot:
   ```bash
   python bot.py
   ```

## Notes
- Use YouTube or other free sources for MP3 downloads.
- Embed metadata using `mutagen`.
- Inline buttons support download and save actions.