from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.operations import get_user, create_user
from config import CURRENCY_NAME, REFERRAL_COMMISSION

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_id = user.id
    username = user.username or user.first_name
    
    # ইউজার চেক করুন
    user_data = await get_user(user_id)
    if not user_data:
        referral_code = context.args[0] if context.args else None
        await create_user(user_id, username, referral_code)
        user_data = await get_user(user_id)
    
    # রেফারেল কোড জেনারেট করুন
    referral_code = f"REF{user_id}"
    
    # ওয়েলকাম মেসেজ
    keyboard = [
        [InlineKeyboardButton("📱 Tasks", callback_data="tasks")],
        [InlineKeyboardButton("💰 Wallet", callback_data="wallet")],
        [InlineKeyboardButton("👥 Referral", callback_data="referral")],
        [InlineKeyboardButton("🏆 Leaderboard", callback_data="leaderboard")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        f"🌑 Welcome to Dark Eclipse, {user.first_name}!\n\n"
        f"💎 Your Balance: {user_data['balance']} {CURRENCY_NAME}\n"
        f"👥 Referral Code: {referral_code}\n"
        f"🔗 Referral Commission: {REFERRAL_COMMISSION}%\n\n"
        f"Start completing tasks to earn {CURRENCY_NAME} tokens!",
        reply_markup=reply_markup
    )

async def main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE, user_data):
    query = update.callback_query
    keyboard = [
        [InlineKeyboardButton("📱 Tasks", callback_data="tasks")],
        [InlineKeyboardButton("💰 Wallet", callback_data="wallet")],
        [InlineKeyboardButton("👥 Referral", callback_data="referral")],
        [InlineKeyboardButton("🏆 Leaderboard", callback_data="leaderboard")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        f"🌑 Dark Eclipse Main Menu\n\n"
        f"💎 Balance: {user_data['balance']} {CURRENCY_NAME}\n"
        f"👥 Referrals: {user_data.get('referral_count', 0)}\n\n"
        f"Choose an option below:",
        reply_markup=reply_markup
    )