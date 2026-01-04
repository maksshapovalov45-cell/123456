import asyncio
from aiogram import Router, types
from aiogram.filters import CommandStart
from aiogram.types import CallbackQuery, ReplyKeyboardRemove

from keyboards.main_menu import start_menu, main_menu, schemes_menu

router = Router()


# ───── /start ─────
@router.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer(
        "💳 **SILENT PROFIT**\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "🔒 _CONFIDENTIAL ACCESS_\n\n"
        "📊 Управление\n"
        "🧠 Стратегии\n"
        "💰 Доход\n\n"
        "⚠️ Доступ ограничен",
        reply_markup=ReplyKeyboardRemove(),
        parse_mode="Markdown"
    )

    await message.answer(
        "👇 Нажмите, чтобы продолжить",
        reply_markup=start_menu
    )


# ───── Главное меню ─────
@router.callback_query(lambda c: c.data == "open_menu")
async def open_menu(callback: CallbackQuery):
    await callback.message.edit_text(
        "📌 **ГЛАВНОЕ МЕНЮ**\n\n"
        "Выберите раздел 👇",
        reply_markup=main_menu,
        parse_mode="Markdown"
    )
    await callback.answer()


# ───── СХЕМЫ ─────
@router.callback_query(lambda c: c.data == "schemes")
async def schemes_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        "Выберите схему 👇",
        reply_markup=schemes_menu
    )
    await callback.answer()


# ───── НАЗАД ─────
@router.callback_query(lambda c: c.data == "back_to_menu")
async def back_to_menu(callback: CallbackQuery):
    await callback.message.edit_text(
        "📌 **ГЛАВНОЕ МЕНЮ**\n\n"
        "Выберите раздел 👇",
        reply_markup=main_menu,
        parse_mode="Markdown"
    )
    await callback.answer()
