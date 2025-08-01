import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Updater,
    CommandHandler,
    MessageHandler,
    Filters,
    CallbackContext,
    ConversationHandler
)

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO
)
logger = logging.getLogger(__name__)

# Conversation states
TWITTER, WALLET = range(2)

# Bot token from environment variable
TOKEN = os.environ.get('TOKEN')

def start(update: Update, context: CallbackContext) -> None:
    """Send welcome message with task buttons."""
    keyboard = [
        [
            InlineKeyboardButton("Join Telegram Group", url='https://t.me/+XjGAPZD62hxhZDNh'),
            InlineKeyboardButton("Follow Twitter", url='https://x.com/RealGoobaCoin'),
        ],
        [InlineKeyboardButton("Follow TikTok", url='https://www.tiktok.com/@realgoobacoin')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    update.message.reply_text(
        "🚀 Welcome to the GoobaCoin Airdrop Bot!\n\n"
        "✅ To qualify for the airdrop:\n"
        "1. Join our Telegram group\n"
        "2. Follow our Twitter\n"
        "3. Follow our TikTok\n"
        "4. Refer friends to boost your chances\n\n"
        "Click the buttons below to complete the tasks:",
        reply_markup=reply_markup
    )
    
    update.message.reply_text(
        "After completing the tasks, send me your Twitter username."
    )
    return TWITTER

def twitter_input(update: Update, context: CallbackContext) -> int:
    """Store Twitter username and ask for SOL wallet."""
    context.user_data['twitter'] = update.message.text
    update.message.reply_text(
        "📝 Now send me your SOL wallet address:"
    )
    return WALLET

def wallet_input(update: Update, context: CallbackContext) -> int:
    """Store wallet address and send confirmation."""
    context.user_data['wallet'] = update.message.text
    update.message.reply_text(
        "🎉 Weldone! Hope you didn't cheat the system?\n\n"
        "3 SOL will be scheduled to your wallet once your referral count is among the top 10.\n\n"
        "⚠️ Please note:\n"
        "- It may take time to process\n"
        "- Only top 10 will be rewarded\n"
        "- Rewards distributed when the project moons\n\n"
        "Good luck! 🚀"
    )
    # Clear user data after completion
    context.user_data.clear()
    return ConversationHandler.END

def cancel(update: Update, context: CallbackContext) -> int:
    """Cancel the conversation."""
    update.message.reply_text('Process cancelled.')
    context.user_data.clear()
    return ConversationHandler.END

def main() -> None:
    """Start the bot."""
    updater = Updater(TOKEN)
    dispatcher = updater.dispatcher

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            TWITTER: [MessageHandler(Filters.text & ~Filters.command, twitter_input)],
            WALLET: [MessageHandler(Filters.text & ~Filters.command, wallet_input)],
        },
        fallbacks=[CommandHandler('cancel', cancel)],
    )

    dispatcher.add_handler(conv_handler)

    # Render.com webhook setup
    PORT = int(os.environ.get('PORT', 5000))
    RENDER_EXTERNAL_URL = os.environ.get('RENDER_EXTERNAL_URL')
    
    if RENDER_EXTERNAL_URL:
        updater.start_webhook(
            listen="0.0.0.0",
            port=PORT,
            url_path=TOKEN,
            webhook_url=f"{RENDER_EXTERNAL_URL}/{TOKEN}"
        )
    else:
        updater.start_polling()

    updater.idle()

if __name__ == '__main__':
    main()
