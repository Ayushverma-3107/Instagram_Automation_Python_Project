from instabot import Bot
import os
from dotenv import load_dotenv

# Load env variables
load_dotenv()

USERNAME = os.getenv("abhi.jsx")
PASSWORD = os.getenv("priyanshu@3107")

# Create bot
bot = Bot()

# Login
bot.login(username=USERNAME, password=PASSWORD)

# Follow a user
bot.follow("github")

# Like latest posts of a user
bot.like_user("github", amount=2)

# Comment on a user post
bot.comment_user("github", amount=1, comment_text="Nice post 👍")

print("✅ Automation Done")