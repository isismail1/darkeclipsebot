import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

# Handlers import
from handlers.start import start_command
from handlers.tasks import show_tasks, complete_task
from handlers.wallet import show_wallet, withdraw_menu
from handlers.referral import show_referral
from handlers.leaderboard import show_leaderboard

from database.operations import init_db, get_user
from config import BOT_TOKEN

# লগিং সেটআপ
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def handle_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    user_data = await get_user(user_id)
    
    if query.data == "tasks":
        await show_tasks(update, context)
    
    elif query.data == "wallet":
        await show_wallet(update, context)
    
    elif query.data == "referral":
        await show_referral(update, context)
    
    elif query.data == "leaderboard":
        await show_leaderboard(update, context)
    
    elif query.data == "main_menu":
        from handlers.start import main_menu
        await main_menu(update, context, user_data)
    
    elif query.data.startswith("task_"):
        await complete_task(update, context)
    
    elif query.data == "withdraw":
        await withdraw_menu(update, context)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    message_text = update.message.text
    
    # EVM wallet address চেক করুন
    if message_text.startswith("0x") and len(message_text) == 42:
        from handlers.wallet import process_withdrawal
        await process_withdrawal(update, context)
    else:
        await update.message.reply_text("Please use the menu buttons to navigate the bot.")

def main():
    # ডাটাবেস ইনিশিয়ালাইজ করুন
    init_db()
    
    # বট অ্যাপ্লিকেশন তৈরি করুন
    application = Application.builder().token(BOT_TOKEN).build()
    
    # হ্যান্ডলার যোগ করুন
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CallbackQueryHandler(handle_button))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # বট শুরু করুন
    print("🤖 Bot is starting...")
    application.run_polling()

if __name__ == "__main__":
    main()