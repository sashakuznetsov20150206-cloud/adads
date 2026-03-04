import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters.command import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

# Включим логирование, чтобы видеть ошибки
logging.basicConfig(level=logging.INFO)

# Твой токен, который дал BotFather
API_TOKEN = '8654974752:AAESssVD8wUVxSTUwcgK56REPYZM6POHoGM'

# Создаем объекты бота и диспетчера
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# --- Это наша "база данных" товаров ---
products = {
    "1": {"name": "Гайд по Python для новичков", "description": "100 страниц полезной информации", "file_id": None},
    "2": {"name": "Чек-лист для запуска бота", "description": "Краткий план действий", "file_id": None}
}

# --- Обработчики команд ---

# Команда /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    builder = InlineKeyboardBuilder()
    # Добавляем кнопки с товарами
    for product_id, product_data in products.items():
        builder.add(types.InlineKeyboardButton(
            text=product_data['name'],
            callback_data=f"product_{product_id}")
        )
    # Выводим кнопки в один столбик
    builder.adjust(1)

    await message.answer(
        "Привет! Я бот-магазин цифровых товаров.\n"
        "Выбери товар, чтобы узнать о нем подробнее:",
        reply_markup=builder.as_markup()
    )

# Обработчик нажатий на инлайн-кнопки
@dp.callback_query(F.data.startswith("product_"))
async def show_product(callback: types.CallbackQuery):
    product_id = callback.data.split("_")[1]
    product = products.get(product_id)

    if product:
        text = f"*{product['name']}*\n\n{product['description']}\n\nСтоимость: 199 руб."
        builder = InlineKeyboardBuilder()
        # Кнопка "Купить"
        builder.add(types.InlineKeyboardButton(
            text="Купить",
            callback_data=f"buy_{product_id}")
        )
        await callback.message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="Markdown")
    await callback.answer()

# Обработчик покупки
@dp.callback_query(F.data.startswith("buy_"))
async def process_buy(callback: types.CallbackQuery):
    product_id = callback.data.split("_")[1]
    product = products.get(product_id)

    if product:
        # Здесь должна быть логика оплаты. Мы ее пропускаем.
        # Сразу отправляем товар.
        await callback.message.answer(f"Спасибо за покупку! Ваш товар: *{product['name']}*", parse_mode="Markdown")
        # Если бы у нас был файл, мы бы отправили его так:
        # await callback.message.answer_document(product['file_id'])
    await callback.answer()

# Запуск бота
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

