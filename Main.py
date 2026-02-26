import time
import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("8787064897:AAEysJYboWjD3hvegm5Vss3wWIkqeQkuGxE")

user_timer = {}
users = set()

# 🟢 START MESSAGE AUTO SEND
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    users.add(user_id)

    keyboard = [
        [InlineKeyboardButton("🔓 Unlock Premium", callback_data="premium")],
        [InlineKeyboardButton("📺 Watch Demo", callback_data="demo")]
    ]

    caption = """🔥 Premium Content Available

👉 Click below to unlock 👇"""

    await update.message.reply_photo(
        photo="https://freeimage.host/i/qfniSh7",
        caption=caption,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# 🔁 AUTO BROADCAST EVERY 30 MIN
async def auto_broadcast(app):
    while True:
        await asyncio.sleep(1800)  # 30 min

        keyboard = [
            [InlineKeyboardButton("🔓 Unlock Premium", callback_data="premium")]
        ]

        for user_id in users:
            try:
                await app.bot.send_message(
                    chat_id=user_id,
                    text="🔥 Limited Offer Again Live!\nClick below 👇",
                    reply_markup=InlineKeyboardMarkup(keyboard)
                )
            except:
                pass


# 🔘 BUTTON HANDLER
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id

    # 🔓 PREMIUM CLICK
    if query.data == "premium":
        msg = await query.message.reply_text("🔄 Checking slots... 90%")

        await asyncio.sleep(2)
        await msg.edit_text("🔄 Processing Payment Gateway... 95%")

        await asyncio.sleep(2)
        await msg.edit_text("🔄 Connecting Secure Server... 100%")

        await asyncio.sleep(1)

        user_timer[user_id] = time.time()

        keyboard = [
            [InlineKeyboardButton("✅ I HAVE PAID", callback_data="check")]
        ]

        caption = """💎 𝐒𝐄𝐂𝐔𝐑𝐄 𝐏𝐀𝐘𝐌𝐄𝐍𝐓 𝐐𝐑

✅ Scan the QR below

🏷️ Price: ₹99
🏦 UPI ID: `paytm.s202su8@pty`

⏳ Valid for 2 minutes
"""

        await query.message.reply_photo(
            photo="https://postimg.cc/y3WhbvtH",
            caption=caption,
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ✅ CHECK PAYMENT
    elif query.data == "check":
        now = time.time()

        if user_id not in user_timer:
            await query.message.reply_text("❌ Restart bot using /start")
            return

        # ⏳ 2 MIN TIMER
        if now - user_timer[user_id] < 120:
            await query.message.reply_text(
                "❌ Payment not detected yet!\n\n⏳ Try again after few seconds"
            )
        else:
            await query.message.reply_text("✅ Payment Received! Access Granted 🎉")

    # 📺 DEMO
    elif query.data == "demo":
        await query.message.reply_text("📺 Demo:\nhttps://your-demo-link.com")


# 🚀 RUN BOT
async def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))

    # background task
    app.create_task(auto_broadcast(app))

    print("Bot Running...")
    await app.run_polling()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
  
