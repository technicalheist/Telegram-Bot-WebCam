from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from dotenv import load_dotenv
import os
from lib.message import send_text, send_image
from lib.screenshot import left_screen_shot, right_screen_shot, main_screen_shot, take_screenshot
from lib.webcam_capture import capture_photo
from lib.helper import delete_file
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

async def capture_messages(update, context: ContextTypes.DEFAULT_TYPE):
    message_text = update.message.text
    chat_id = update.message.chat.id
    print(f"Received message: {message_text} from Chat ID: {chat_id}")

async def capture_action(update, context: ContextTypes.DEFAULT_TYPE):
    command_text = update.message.text.replace("@your_bot_username_here", "").replace("/", "").strip()
    user_name = update.message.from_user.username
    user_id = update.message.from_user.id
    chat_id = update.message.chat.id
    photo = globals()[command_text]()
    await send_image(photo, "", chat_id)
    delete_file(photo)
    

if __name__ == "__main__":
    if not BOT_TOKEN:
        raise ValueError("Bot token not found in environment variables.")
    
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Handler to capture regular messages (non-command messages)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, capture_messages))

    # Handler to capture commands (messages starting with "/")
    app.add_handler(MessageHandler(filters.COMMAND, capture_action))

    app.run_polling()
