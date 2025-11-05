from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.operations import get_user, update_balance, add_transaction
from config import MIN_WITHDRAW, CURRENCY_NAME

async def show_wallet(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    user_data = await get_user(user_id)
    
    keyboard = [
        [InlineKeyboardButton("💳 Withdraw", callback_data="withdraw")],
        [InlineKeyboardButton("📊 Transaction History", callback_data="history")],
        [InlineKeyboardButton("🔙 Back", callback_data="main_menu")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        f"💰 Your Wallet\n\n"
        f"Balance: {user_data['balance']} {CURRENCY_NAME}\n"
        f"Minimum Withdraw: {MIN_WITHDRAW} {CURRENCY_NAME}\n\n"
        f"Withdraw your {CURRENCY_NAME} tokens to your EVM wallet.",
        reply_markup=reply_markup
    )

async def withdraw_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    user_data = await get_user(user_id)
    
    if user_data['balance'] >= MIN_WITHDRAW:
        await query.edit_message_text(
            f"💳 Withdrawal\n\n"
            f"Your Balance: {user_data['balance']} {CURRENCY_NAME}\n"
            f"Minimum Withdraw: {MIN_WITHDRAW} {CURRENCY_NAME}\n\n"
            f"To withdraw, please send your EVM wallet address to this chat.\n\n"
            f"Example: 0x742d35Cc6634C0532925a3b8Dc9A..."
        )
    else:
        await query.edit_message_text(
            f"❌ Insufficient Balance\n\n"
            f"Your Balance: {user_data['balance']} {CURRENCY_NAME}\n"
            f"Minimum Required: {MIN_WITHDRAW} {CURRENCY_NAME}\n\n"
            f"Complete more tasks to reach the minimum withdrawal amount.",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("📋 Tasks", callback_data="tasks")]])
        )

async def process_withdrawal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_data = await get_user(user_id)
    message_text = update.message.text
    
    # EVM wallet address চেক করুন (সিম্পল ভেরিফিকেশন)
    if message_text.startswith("0x") and len(message_text) == 42:
        if user_data['balance'] >= MIN_WITHDRAW:
            # Withdrawal process
            withdrawal_amount = user_data['balance']
            await update_balance(user_id, -withdrawal_amount)
            await add_transaction(user_id, -withdrawal_amount, f"Withdrawal to {message_text}")
            
            await update.message.reply_text(
                f"✅ Withdrawal Request Submitted!\n\n"
                f"Amount: {withdrawal_amount} {CURRENCY_NAME}\n"
                f"Address: {message_text}\n\n"
                f"Your withdrawal is being processed. It may take 24-48 hours."
            )
        else:
            await update.message.reply_text(
                f"❌ Insufficient balance for withdrawal.\n"
                f"Minimum: {MIN_WITHDRAW} {CURRENCY_NAME}\n"
                f"Your Balance: {user_data['balance']} {CURRENCY_NAME}"
            )