import pymongo
from datetime import datetime
from config import MONGO_URL
import logging

logger = logging.getLogger(__name__)

client = None
db = None

def init_db():
    global client, db
    try:
        client = pymongo.MongoClient(MONGO_URL)
        db = client["dark_eclipse_bot"]
        logger.info("✅ MongoDB connected successfully")
    except Exception as e:
        logger.error(f"❌ MongoDB connection failed: {e}")

async def get_user(user_id):
    if not db:
        init_db()
    user = db.users.find_one({"user_id": user_id})
    return user

async def create_user(user_id, username, referred_by=None):
    if not db:
        init_db()
    
    user_data = {
        "user_id": user_id,
        "username": username,
        "balance": 0.0,
        "referral_code": f"REF{user_id}",
        "referral_count": 0,
        "referral_earnings": 0.0,
        "completed_tasks": [],
        "joined_date": datetime.now(),
        "referred_by": referred_by
    }
    
    result = db.users.insert_one(user_data)
    
    # রেফারেল বোনাস
    if referred_by:
        referrer_id = int(referred_by[3:]) if referred_by.startswith("REF") else None
        if referrer_id:
            referrer = await get_user(referrer_id)
            if referrer:
                referral_bonus = 10
                await update_balance(referrer_id, referral_bonus)
                await add_transaction(referrer_id, referral_bonus, "Referral welcome bonus")
                
                db.users.update_one(
                    {"user_id": referrer_id},
                    {"$inc": {"referral_count": 1}}
                )
    
    return result.inserted_id

async def update_balance(user_id, amount):
    if not db:
        init_db()
    
    result = db.users.update_one(
        {"user_id": user_id},
        {"$inc": {"balance": amount}}
    )
    return result.modified_count

async def add_transaction(user_id, amount, description):
    if not db:
        init_db()
    
    transaction = {
        "user_id": user_id,
        "amount": amount,
        "description": description,
        "date": datetime.now()
    }
    
    result = db.transactions.insert_one(transaction)
    return result.inserted_id

async def get_top_users(limit=10):
    if not db:
        init_db()
    
    users = db.users.find().sort("balance", -1).limit(limit)
    return list(users)

async def get_user_count():
    if not db:
        init_db()
    
    return db.users.count_documents({})