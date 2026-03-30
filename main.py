import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from keyboards import get_main_menu, get_contact_menu, get_back_menu, get_calculator_menu

# --- Configuration ---
TOKEN = "8735327225:AAHxac0rgLCeoB4ds2RDHpESrlIX0Wr7Oc4"
WAREHOUSE_ADDRESS = "📍 Ombor manzili: Samanbay 8 koshe\n🇨🇳 China Warehouse Address: [Samanbay 8 street template]"
CONTACT_PHONE = "+998 91 255 53 09"
SHIPPING_RATE = 5.5 # USD per kg

# --- Bot Initialization ---
bot = Bot(token=TOKEN)
dp = Dispatcher()
logging.basicConfig(level=logging.INFO, stream=sys.stdout)

# --- Handlers ---

@dp.message(CommandStart())
async def cmd_start(msg: Message):
    await msg.answer(
        f"Assalomu alaykum, {msg.from_user.full_name}! 👋\n\n"
        "Kargo xizmatimizga xush kelibsiz. Biz bilan yuklaringizni xavfsiz va tez yetkazishingiz mumkin.",
        reply_markup=get_main_menu()
    )

@dp.message(F.text == "📦 Mening yuklarim")
async def my_packages(msg: Message):
    await msg.answer(
        "📦 Hozirda sizning aktiv yuklaringiz mavjud emas.\n\n"
        "Yukingizni kuzatish uchun trek raqamni kiriting:",
        reply_markup=get_back_menu()
    )

@dp.message(F.text == "📍 Ombor manzillari")
async def warehouse_info(msg: Message):
    await msg.answer(
        f"📍 **Ombor manzili:**\n\n"
        f"**Manzil:** {WAREHOUSE_ADDRESS}\n\n"
        "Ushbu manzilga yuklaringizni yuborishingiz mumkin. Savollaringiz bo'lsa @almagul_19 bilan bog'laning.",
        parse_mode="Markdown"
    )

@dp.message(F.text == "🧮 Kalkulyator")
async def calculator(msg: Message):
    await msg.answer(
        "🧮 Yetkazib berish narxini hisoblash:\n\n"
        f"Hozirgi tarif: **${SHIPPING_RATE}/kg**\n\n"
        "Yukingiz og'irligini tanlang yoki kiriting:",
        reply_markup=get_calculator_menu(),
        parse_mode="Markdown"
    )

@dp.callback_query(F.data.startswith("calc_"))
async def calc_process(call: CallbackQuery):
    weight_str = call.data.split("_")[1]
    if weight_str == "custom":
        await call.message.answer("Iltimos, yuk og'irligini kg da kiriting (masalan: 12.5):")
    else:
        weight = float(weight_str)
        total = weight * SHIPPING_RATE
        await call.message.answer(f"✅ Hisob-kitob:\n\nOg'irligi: {weight} kg\nTarif: ${SHIPPING_RATE}/kg\n**Jami: ${total:.2f}**", parse_mode="Markdown")
    await call.answer()

@dp.message(F.text == "📞 Aloqa")
async def contact_us(msg: Message):
    await msg.answer(
        f"📞 **Bog'lanish uchun:**\n\n"
        f"Telefon: {CONTACT_PHONE}\n"
        "Ish vaqti: 09:00 - 18:00\n\n"
        "Telegram orqali ham bog'lanishingiz mumkin:",
        reply_markup=get_contact_menu(),
        parse_mode="Markdown"
    )

@dp.message(F.text == "⬅️ Orqaga")
async def back_to_main(msg: Message):
    await msg.answer("Asosiy menyuga qaytdingiz.", reply_markup=get_main_menu())

@dp.message()
async def echo_handler(msg: Message):
    # If not a command, treat it as a tracking number for now
    await msg.answer(f"🔍 Trek raqam qidirilmoqda: {msg.text}\n\nMa'lumot topilmadi. Iltimos, raqamni qayta tekshiring.")

async def main():
    print("Bot is starting...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
