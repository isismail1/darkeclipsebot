from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.operations import get_user
from config import REFERRAL_COMMISSION, CURRENCY_NAME

async def show_referral(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    user_data = await get_user(user_id)
    
    referral_code = f"REF{user_id}"
    bot_username = (await context.bot.get_me()).username
    referral_link = f"https://t.me/{bot_username}?start={referral_code}"
    
    keyboard = [
        [InlineKeyboardButton("🔗 Share Referral", url=f"https://t.me/share/url?url={referral_link}&text=Join%20Dark%20Eclipse%20and%20earn%20DARK%20tokens!")],
        [InlineKeyboardButton("🔙 Back", callback_data="main_menu")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        f"👥 Referral System\n\n"
        f"Your Referral Code: {referral_code}\n"
        f"Your Referral Link: {referral_link}\n\n"
        f"Earn {REFERRAL_COMMISSION}% of your friends' earnings!\n"
        f"Total Referrals: {user_data.get('referral_count', 0)}\n"
        f"Referral Earnings: {user_data.get('referral_earnings', 0)} {CURRENCY_NAME}",
        reply_markup=reply_markup
    )