import os

# Environment variables থেকে পড়ুন
BOT_TOKEN = os.getenv('BOT_TOKEN', '7503167546:AAFHbXbcQFSVHqe-Qsfg5KCFIGQVOudTyFw')
MONGO_URL = os.getenv('MONGO_URL', 'mongodb+srv://mihossen2005_db_user:OKYxkuLiAtQEfeGN@cluster0.ek0q4ko.mongodb.net/?appName=Cluster0')

# টাস্ক রিওয়ার্ড
TASK_REWARDS = {
    "watch_ads": 5,
    "join_telegram": 5,
    "follow_twitter": 5,
    "youtube": 5,
    "promotion": 10
}

REFERRAL_COMMISSION = 10
MIN_WITHDRAW = 500
CURRENCY_NAME = "DARK"
BOT_USERNAME = "DarkEclipseBot"