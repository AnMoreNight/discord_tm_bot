import discord
from discord.ext import tasks
import os
from dotenv import load_dotenv
from datetime import datetime, time
import pytz

load_dotenv()

# Create a Discord client
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# Store the target channel
target_channel = None

# Track last sent times to avoid duplicates (format: {message_key: last_date})
last_sent = {}

# Define scheduled messages
# Format: (days_of_week, hour, minute, message)
# days_of_week: list of weekday numbers (0=Monday, 6=Sunday) or None for everyday
# Use None for everyday, or list like [4] for Friday, [5] for Saturday
scheduled_messages = [
    (None, 0, 0, "Please organize your internet log."),  # Everyday 00:00
    (None, 7, 50, "Let's have breakfast."),  # Everyday 07:50
    ([4], 21, 0, "Please report your estimate score of this month."),  # Friday 21:00
    (None, 11, 50, "Let's have lunch."),  # Everyday 11:50
    (None, 19, 25, "Let's have dinner."),  # Everyday 19:25
    ([0, 1, 2, 3, 4], 1, 50, "Time for a midnight snack!"),  # Monday-Friday 01:50
    ([5], 22, 0, "Please do weeklyreport."),  # Saturday 22:00
]

def get_timezone():
    """Get timezone from environment variable or default to Asia/Tokyo"""
    tz_str = os.getenv('TIMEZONE', 'Asia/Tokyo')
    try:
        return pytz.timezone(tz_str)
    except:
        return pytz.timezone('Asia/Tokyo')

@client.event
async def on_ready():
    print(f'{client.user} has logged in!')
    
    # Get the channel ID from environment variable
    channel_id = os.getenv('DISCORD_CHANNEL_ID')
    if channel_id:
        try:
            global target_channel
            target_channel = client.get_channel(int(channel_id))
            if target_channel:
                print(f'Target channel set to: {target_channel.name} ({target_channel.id})')
            else:
                print(f'Warning: Channel with ID {channel_id} not found. Make sure the bot is in the server and can see the channel.')
        except ValueError:
            print(f'Error: Invalid channel ID format: {channel_id}')
    else:
        print('Warning: DISCORD_CHANNEL_ID not set. Bot will not send messages.')
    
    # Start the scheduled message task
    scheduled_task.start()

@tasks.loop(minutes=1)
async def scheduled_task():
    if not target_channel:
        return
    
    tz = get_timezone()
    now = datetime.now(tz)
    current_time = now.time()
    current_weekday = now.weekday()  # 0=Monday, 6=Sunday
    
    for days, hour, minute, message in scheduled_messages:
        # Create a unique key for this message
        message_key = f"{days}_{hour}_{minute}_{message}"
        
        # Check if it's the right day
        if days is not None and current_weekday not in days:
            continue
        
        # Check if it's the right time (within the same minute)
        if current_time.hour == hour and current_time.minute == minute:
            # Check if we already sent this message today
            today = now.date()
            if last_sent.get(message_key) != today:
                try:
                    await target_channel.send(message)
                    last_sent[message_key] = today
                    print(f'Sent scheduled message: {message} at {now.strftime("%Y-%m-%d %H:%M:%S")}')
                except discord.errors.Forbidden:
                    print(f'Error: Bot does not have permission to send messages in {target_channel.name}')
                except Exception as e:
                    print(f'Error sending message: {e}')

# Run the bot
if __name__ == "__main__":
    # Get bot token from environment variable or use a placeholder
    token = os.getenv('DISCORD_BOT_TOKEN')
    if not token:
        print("Error: DISCORD_BOT_TOKEN environment variable not set!")
        print("Please set your bot token as an environment variable or modify this script.")
        token = input("Enter your bot token: ").strip()
    
    if token:
        client.run(token)
    else:
        print("No token provided. Exiting.")

