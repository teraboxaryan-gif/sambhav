import requests
from telegram import (
    Update,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes
)

# ================= CONFIG =================
TOKEN = "8892864668:AAFN9s1_zhtmOLfyJaIAf8nQS7KPeOn1ED8"
API_URL = "http://number-free1year.vercel.app/?apikey=toxicadminn&number="
CHANNEL_USERNAME = "@aryannobleet"
# ==========================================


async def check_joined(context, user_id):
    try:
        member = await context.bot.get_chat_member(
            CHANNEL_USERNAME,
            user_id
        )
        return member.status in [
            "member",
            "administrator",
            "creator"
        ]
    except:
        return False


async def force_join(update, context):
    keyboard = [[
        InlineKeyboardButton(
            "📢 JOIN CHANNEL",
            url=f"https://t.me/{CHANNEL_USERNAME.replace('@', '')}"
        )
    ]]

    await update.message.reply_text(
        "👺 Bot use karne ke liye pehle channel join karo"
        "👉AGAR CHANNEL JOIN HOGA TO BOT KAAM KREGA"
        "👉JOIN KRNE KE BAAD START BOT KRNA 🐉.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    joined = await check_joined(
        context,
        update.effective_user.id
    )

    if not joined:
        await force_join(update, context)
        return

    await update.message.reply_text(
        "👋 Welcome to Aryan Num Info Bot\n\n"
        "INDIAN NUMBER DAALO OR INFO LELO 😎.\n"
        "@team_sad001 owner🐉\n"
        "MADE BY ARYAN"
    )


async def lookup_number(update: Update, context: ContextTypes.DEFAULT_TYPE):

    joined = await check_joined(
        context,
        update.effective_user.id
    )

    if not joined:
        await force_join(update, context)
        return

    number = update.message.text.strip()

    if not number.isdigit() or len(number) != 10:
        await update.message.reply_text(
            "❌ Valid 10 digit mobile number bhejo."
        )
        return

    try:
        response = requests.get(
            f"{API_URL}{number}",
            timeout=20
        )

        data = response.json()

        if not data.get("success"):
            await update.message.reply_text("❌ API Error")
            return

        result = data.get("result", {})
        records = result.get("results", [])

        if not records:
            await update.message.reply_text("❌ No records found")
            return

        msg = "✅ INFORMATION FOUND\n\n"

        for info in records:

            name = info.get("name", "N/A")
            father = info.get("father_name", info.get("fname", "N/A"))
            mobile = info.get("mobile", info.get("num", "N/A"))
            alternate = info.get("alternate_number", mobile)
            circle = info.get("circle", "N/A")
            aadhaar = info.get("aadhaar", info.get("aadhar", "N/A"))
            address = info.get("address", "N/A")
            email = info.get("email", "N/A")

            msg += (
                f"👤 Name: {name}\n"
                f"👨 Father: {father}\n"
                f"📱 Mobile: {mobile}\n"
                f"📧 Email: {email}\n"
                f"☎️ Alternate: {alternate}\n"
                f"📡 Circle: {circle}\n"
                f"🆔 Aadhaar: {aadhaar}\n"
                f"🏠 Address: {address}\n\n"
                f"━━━━━━━━━━━━━━\n\n"
            )

        await update.message.reply_text(msg[:4000])

    except Exception as e:
        await update.message.reply_text(
            f"❌ Error:\n{str(e)}"
        )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            lookup_number
        )
    )

    print("🤖 Aryan Num Info Bot Running...")
    app.run_polling()


if __name__ == "__main__":
    main()