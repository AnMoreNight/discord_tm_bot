# Discord Ping Bot

A simple Discord bot that sends "ping" messages every 10 seconds.

## Setup

1. Install Python 3.8 or higher

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Get a Discord Bot Token:
   - Go to https://discord.com/developers/applications
   - Create a new application
   - Go to the "Bot" section
   - Click "Add Bot"
   - Copy the bot token

4. Invite the bot to your server:
   - Go to the "OAuth2" > "URL Generator" section
   - Select "bot" scope
   - Select "Send Messages" permission
   - Copy the generated URL and open it in your browser to invite the bot

5. Get a Channel ID:
   - Enable Developer Mode in Discord: User Settings > Advanced > Developer Mode
   - Right-click on the channel where you want the bot to send messages
   - Select "Copy ID"
   - This is the channel ID you'll need

6. Create a `.env` file in the project directory:
   ```
   DISCORD_BOT_TOKEN=your_bot_token_here
   DISCORD_CHANNEL_ID=your_channel_id_here
   ```
   Or set them as environment variables:
   ```bash
   # Windows PowerShell
   $env:DISCORD_BOT_TOKEN="your_token_here"
   $env:DISCORD_CHANNEL_ID="your_channel_id_here"
   
   # Windows CMD
   set DISCORD_BOT_TOKEN=your_token_here
   set DISCORD_CHANNEL_ID=your_channel_id_here
   
   # Linux/Mac
   export DISCORD_BOT_TOKEN="your_token_here"
   export DISCORD_CHANNEL_ID="your_channel_id_here"
   ```

7. Run the bot:
   ```bash
   python bot.py
   ```

## Scheduled Messages

The bot sends the following scheduled messages:

- **Everyday at 00:00** - "Please organize your internet log."
- **Friday at 21:00** - "Please report your estimate score of this month."
- **Everyday at 11:50** - "Let's have lunch."
- **Everyday at 19:50** - "Let's have dinner."
- **Saturday at 22:00** - "Please do weeklyreport."

All times are in **Asia/Tokyo** timezone by default. You can change this by setting the `TIMEZONE` environment variable (e.g., `TIMEZONE=America/New_York`).

## Note

The bot checks every minute and sends messages at the scheduled times. Make sure the bot has permission to send messages in the specified channel.

