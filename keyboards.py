from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def get_main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📦 Mening yuklarim"), KeyboardButton(text="📍 Ombor manzillari")],
            [KeyboardButton(text="🧮 Kalkulyator"), KeyboardButton(text="📞 Aloqa")],
            [KeyboardButton(text="⚙️ Sozlamalar")]
        ],
        resize_keyboard=True,
        input_field_placeholder="Kerakli bo'limni tanlang..."
    )

def get_contact_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="👨‍💻 Admin bilan bog'lanish", url="https://t.me/almagul_19")],
            [InlineKeyboardButton(text="📞 Qo'ng'iroq qilish", callback_data="call_support")]
        ]
    )

def get_back_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="⬅️ Orqaga")]
        ],
        resize_keyboard=True
    )

def get_calculator_menu():
    # Example inline calculator or weight selection
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="1 kg", callback_data="calc_1"), InlineKeyboardButton(text="5 kg", callback_data="calc_5")],
            [InlineKeyboardButton(text="10 kg", callback_data="calc_10"), InlineKeyboardButton(text="Boshqa miqdor", callback_data="calc_custom")]
        ]
    )
