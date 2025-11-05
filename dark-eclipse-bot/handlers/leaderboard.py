from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.operations import get_top_users, get_user_count
from config import CURRENCY_NAME

async def show_leaderboard(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    top_users = await get_top_users(10)
    total_users = await get_user_count()
    
    leaderboard_text = "🏆 Top 10 Users\n\n"
    for i, user in enumerate(top_users, 1):
        leaderboard_text += f"{i}. {user['username']} - {user['balance']} {CURRENCY_NAME}\n"
    
    leaderboard_text += f"\nTotal Users: {total_users}"
    
    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="main_menu")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(leaderboard_text, reply_markup=reply_markup)