from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Кнопка входа
start_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🚪 ПЕРЕЙТИ В МЕНЮ",
                callback_data="open_menu"
            )
        ]
    ]
)

# Главное меню
main_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="📊 СХЕМЫ", callback_data="schemes"),
            InlineKeyboardButton(text="📚 МАТЕРИАЛЫ", callback_data="materials")
        ],
        [
            InlineKeyboardButton(text="💳 РЕКВИЗИТЫ", callback_data="requisites")
        ]
    ]
)

# Меню схем (ВСЕ СХЕМЫ + СМАЙЛИКИ)
schemes_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🚗 МРЕО",
                url="https://telegra.ph/MREO-01-03"
            )
        ],
        [
            InlineKeyboardButton(
                text="☁️ iCLOUD",
                url="https://telegra.ph/Icloud-01-04-2"
            )
        ],
        [
            InlineKeyboardButton(
                text="🚘 АРЕНДА / ПРОДАЖА ТС",
                url="https://telegra.ph/ArendaProdazha-avtomobilya-01-04"
            )
        ],
        [
            InlineKeyboardButton(
                text="🌍 РАБОТА ЗА ГРАНИЦЕЙ",
                url="https://telegra.ph/Rabota-za-granicej-01-04"
            )
        ],
        [
            InlineKeyboardButton(
                text="⬅️ Назад в меню",
                callback_data="back_to_menu"
            )
        ]
    ]
)
