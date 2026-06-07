from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8654713302:AAG0_JjFAIkzkvZn_ulzQ-Tg0BLGVyTHjUI"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("?? Analisa XAUUSD", callback_data="xau")],
        [InlineKeyboardButton("? Analisa BTCUSD", callback_data="btc")],
        [InlineKeyboardButton("?? Scan Market", callback_data="scan")],
        [InlineKeyboardButton("?? Paket Premium", callback_data="premium")],
        [InlineKeyboardButton("?? Aktivasi Akun", callback_data="aktivasi")],
        [InlineKeyboardButton("?? Support", callback_data="support")],
    ]

    text = """
?? SIMPLE TRADING SIGNAL

Bot analisa XAUUSD & BTC berbasis ICT/SMC.

Fitur:
? Analisa XAUUSD
? Analisa BTCUSD
? Probability Score
? Area Entry, SL, TP
? Alert High Probability

Silakan pilih menu:
"""

    await update.message.reply_text(
        text,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "xau":
        await query.message.reply_text(
            """
?? FITUR PREMIUM

?? Analisa XAUUSD hanya tersedia untuk member premium.

Silakan aktifkan paket premium dulu.
"""
        )

    elif query.data == "btc":
        await query.message.reply_text(
            """
?? FITUR PREMIUM

? Analisa BTCUSD hanya tersedia untuk member premium.

Silakan aktifkan paket premium dulu.
"""
        )

    elif query.data == "scan":
        await query.message.reply_text(
            """
?? FITUR PREMIUM

?? Scan Market hanya tersedia untuk member premium.

Fitur ini akan scan:
- XAUUSD
- BTCUSD
- High Probability Setup
"""
        )

    elif query.data == "premium":
        await query.message.reply_text(
            """
?? PAKET PREMIUM

1 Minggu  : Rp49.000
1 Bulan   : Rp149.000
Lifetime : Rp499.000

Benefit:
? Analisa XAUUSD
? Analisa BTCUSD
? Entry Area
? Stop Loss
? Take Profit
? Probability Score
? Edukasi ICT/SMC

Untuk order, klik menu Support.
"""
        )

    elif query.data == "aktivasi":
        await query.message.reply_text(
            """
?? AKTIVASI AKUN

Kirim bukti pembayaran ke admin.

Format:
Nama:
Username Telegram:
Paket:
Bukti Transfer:

Setelah dicek, akun kamu akan diaktifkan.
"""
        )

    elif query.data == "support":
        await query.message.reply_text(
            """
?? SUPPORT

Hubungi admin:
@username_admin_lu

Ganti @username_admin_lu dengan username Telegram kamu.
"""
        )


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

print("Bot premium jalan...")
app.run_polling()