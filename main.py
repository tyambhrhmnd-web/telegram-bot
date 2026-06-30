from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from datetime import datetime
import os

BOT_TOKEN ="8619700010:AAF0nvZ_mOYgKPlds4C1kxnZ2xUWK5RCkZM#000000"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat

    now = datetime.utcnow()

    username = f"@{user.username}" if user.username else "ندارد"
    premium = "✅ دارد" if getattr(user, "is_premium", False) else "❌ ندارد"

    text = f"""
━━━━━━━━━━━━━━━━━━━━━━
🤖 <b>Bot Information</b>

👤 <b>Name:</b> {user.full_name}
📝 <b>Username:</b> {username}
🆔 <b>User ID:</b> <code>{user.id}</code>
💬 <b>Chat ID:</b> <code>{chat.id}</code>
🌐 <b>Language:</b> {user.language_code}
⭐ <b>Telegram Premium:</b> {premium}
🤖 <b>Bot Account:</b> {"Yes" if user.is_bot else "No"}

📅 <b>Date:</b> {now.strftime("%Y-%m-%d")}
⏰ <b>Time (UTC):</b> {now.strftime("%H:%M:%S")}

━━━━━━━━━━━━━━━━━━━━━━
✅ <b>Bot Status:</b> Online
🚀 <b>Version:</b> 1.0
"""

    await update.message.reply_text(text, parse_mode="HTML")

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("Bot is running...")
app.run_polling()