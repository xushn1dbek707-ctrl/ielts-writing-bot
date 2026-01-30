import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from groq import Groq

# Kalitlarni Render sozlamalaridan oladi
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

client = Groq(api_key=GROQ_API_KEY)
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Salom! IELTS Writing botingiz ishga tushdi. Matn yuboring!")

@dp.message()
async def check_writing(message: types.Message):
    status_msg = await message.answer("Tahlil qilinmoqda...")
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are an IELTS examiner. Analyze the text and give a band score."},
                {"role": "user", "content": message.text}
            ],
            model="llama-3.3-70b-versatile",
        )
        await status_msg.edit_text(chat_completion.choices[0].message.content)
    except Exception as e:
        await status_msg.edit_text("Xatolik yuz berdi.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
