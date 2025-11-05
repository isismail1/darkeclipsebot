from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.operations import update_balance, add_transaction, get_user
from config import TASK_REWARDS, CURRENCY_NAME

async def show_tasks(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    keyboard = [
        [InlineKeyboardButton("📺 Watch Ads (5 DARK)", callback_data="task_watch_ads")],
        [InlineKeyboardButton("📢 Join Telegram (5 DARK)", callback_data="task_join_telegram")],
        [InlineKeyboardButton("🐦 Follow Twitter (5 DARK)", callback_data="task_follow_twitter")],
        [InlineKeyboardButton("📹 YouTube (5 DARK)", callback_data="task_youtube")],
        [InlineKeyboardButton("📈 Promotion (10 DARK)", callback_data="task_promotion")],
        [InlineKeyboardButton("🔙 Back", callback_data="main_menu")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        "📋 Available Tasks:\n\n"
        "Complete tasks to earn DARK tokens:\n"
        "• Watch Ads - 5 DARK\n"
        "• Join Telegram - 5 DARK\n"
        "• Follow Twitter - 5 DARK\n"
        "• YouTube - 5 DARK\n"
        "• Promotion - 10 DARK",
        reply_markup=reply_markup
    )

async def complete_task(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    user_data = await get_user(user_id)
    
    task_type = query.data[5:]  # Remove "task_" prefix
    task_name = task_type.replace("_", " ").title()
    reward = TASK_REWARDS.get(task_type, 0)
    
    if task_type not in user_data.get('completed_tasks', []):
        # টাস্ক কমপ্লিট করুন
        await update_balance(user_id, reward)
        await add_transaction(user_id, reward, f"Task: {task_name}")
        
        # কমপ্লিটেড টাস্ক আপডেট করুন
        from database.operations import db
        db.users.update_one(
            {"user_id": user_id},
            {"$push": {"completed_tasks": task_type}}
        )
        
        keyboard = [[InlineKeyboardButton("📋 More Tasks", callback_data="tasks")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            f"✅ Task Completed!\n\n"
            f"Task: {task_name}\n"
            f"Reward: {reward} {CURRENCY_NAME}\n\n"
            f"New Balance: {user_data['balance'] + reward} {CURRENCY_NAME}",
            reply_markup=reply_markup
        )
    else:
        await query.edit_message_text(
            f"❌ You have already completed this task!\n\n"
            f"Task: {task_name}\n"
            f"Choose another task to complete.",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("📋 More Tasks", callback_data="tasks")]])
        )