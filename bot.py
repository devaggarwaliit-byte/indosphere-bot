from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

TOKEN = "7737344154:AAE1_UxYAoJBDtHuAMx1RsaIY0QfncrpYBw"

CHANNEL_1 = "@team_Bharat01"
CHANNEL_2 = "@indo_sphere"

GROUP_ID = -1003867100870  # 👈 your group ID

user_state = {}

# Check join
async def is_user_joined(user_id, bot):
    try:
        m1 = await bot.get_chat_member(CHANNEL_1, user_id)
        m2 = await bot.get_chat_member(CHANNEL_2, user_id)

        return m1.status in ['member','administrator','creator'] and \
               m2.status in ['member','administrator','creator']
    except:
        return False

# START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Join Channel 1", url=f"https://t.me/{CHANNEL_1[1:]}")],
        [InlineKeyboardButton("Join Channel 2", url=f"https://t.me/{CHANNEL_2[1:]}")],
        [InlineKeyboardButton("✅ Verify", callback_data="verify")]
    ]

    await update.message.reply_text(
        "🇮🇳 Welcome to Team Bharat\n\n"
        "To continue, join both channels and click VERIFY.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# VERIFY
async def verify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id

    if await is_user_joined(user_id, context.bot):
        keyboard = [
            [InlineKeyboardButton("📩 Contact", callback_data="contact")],
            [InlineKeyboardButton("🤝 Collab", callback_data="collab")],
            [InlineKeyboardButton("📢 Promo", callback_data="promo")],
            [InlineKeyboardButton("🧠 Tip", callback_data="tip")],
            [InlineKeyboardButton("🆘 Support", callback_data="support")],
            [InlineKeyboardButton("📊 Status", callback_data="status")]
        ]

        await query.message.reply_text(
            "✅ Verified! Choose an option:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    else:
        await query.message.reply_text("❌ Join both channels first.")

# BUTTON HANDLER
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    option = query.data
    user_id = query.from_user.id

    if option in ["contact", "collab", "promo", "tip", "support"]:
        user_state[user_id] = option
        await query.message.reply_text(f"✉️ Send your message for {option.upper()}")

    elif option == "status":
        await query.message.reply_text("📊 If sent, your request has been received.")

# MESSAGE HANDLER (SEND TO GROUP)
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text

    if user_id in user_state:
        category = user_state[user_id]

        await context.bot.send_message(
            chat_id=GROUP_ID,
            text=f"📩 {category.upper()} REQUEST\n\n"
                 f"👤 {update.effective_user.first_name}\n"
                 f"🆔 {user_id}\n\n"
                 f"💬 {text}"
        )

        await update.message.reply_text("✅ Your message has been sent to Team Bharat")
        del user_state[user_id]

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(verify, pattern="verify"))
app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

app.run_polling()
