import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command

API_TOKEN = '8719918826:AAEqzZjAq8-A7Isp59OQaPvARNTL9gbNHZs'
ADMIN_ID = 1734223737

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Хранилище активных ПК: { "Имя_ПК": "chat_id_процесса" }
online_pcs = {}
selected_pc = None

@dp.message(Command("start"))
async def start(message: types.Message):
    if message.from_user.id == ADMIN_ID:
        await message.answer("Центр управления запущен.\n/list — список ПК\n/select [имя] — выбрать ПК")

@dp.message(Command("list"))
async def list_items(message: types.Message):
    if not online_pcs:
        await message.answer("Нет подключенных устройств.")
    else:
        text = "Список ПК в сети:\n" + "\n".join([f"🖥 {name}" for name in online_pcs.keys()])
        await message.answer(text)

@dp.message(F.text.startswith("/select "))
async def select(message: types.Message):
    global selected_pc
    selected_pc = message.text.split(" ")[1]
    await message.answer(f"Выбрано устройство: {selected_pc}")

# Пересылка всех остальных сообщений выбранному ПК
@dp.message()
async def forward_to_pc(message: types.Message):
    if message.from_user.id == ADMIN_ID and selected_pc in online_pcs:
        # Отправляем команду конкретному ПК
        await bot.send_message(online_pcs[selected_pc], message.text)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())