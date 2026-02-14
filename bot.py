import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage

TOKEN = "8043571996:AAFblx0Tc6vjkDR1vU_A0ZSvICB6zeC3aAk"
CHAT_ID = "-1002687670801"

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())


class Form(StatesGroup):
    fio = State()
    city = State()
    phone = State()
    activity = State()
    experience_years = State()
    skills = State()
    project_experience = State()
    portfolio = State()
    cooperation_format = State()
    interest_reason = State()
    project_success = State()


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await message.answer("Добро пожаловать! Заполните анкету.\n\nВведите ФИО:")
    await state.set_state(Form.fio)


@dp.message(Form.fio)
async def get_fio(message: Message, state: FSMContext):
    await state.update_data(fio=message.text)
    await message.answer("Город проживания:")
    await state.set_state(Form.city)


@dp.message(Form.city)
async def get_city(message: Message, state: FSMContext):
    await state.update_data(city=message.text)
    await message.answer("Ваш Telegram или номер телефона:")
    await state.set_state(Form.phone)


@dp.message(Form.phone)
async def get_phone(message: Message, state: FSMContext):
    await state.update_data(phone=message.text)
    await message.answer("Ваша основная сфера деятельности:")
    await state.set_state(Form.activity)


@dp.message(Form.activity)
async def get_activity(message: Message, state: FSMContext):
    await state.update_data(activity=message.text)
    await message.answer("Сколько лет вы работаете в этой сфере?")
    await state.set_state(Form.experience_years)


@dp.message(Form.experience_years)
async def get_exp(message: Message, state: FSMContext):
    await state.update_data(experience_years=message.text)
    await message.answer("Ключевые навыки (3–5 пунктов):")
    await state.set_state(Form.skills)


@dp.message(Form.skills)
async def get_skills(message: Message, state: FSMContext):
    await state.update_data(skills=message.text)
    await message.answer("Опыт участия в проектах (1–2 примера):")
    await state.set_state(Form.project_experience)


@dp.message(Form.project_experience)
async def get_projects(message: Message, state: FSMContext):
    await state.update_data(project_experience=message.text)
    await message.answer("Ссылка на портфолио (если есть):")
    await state.set_state(Form.portfolio)


@dp.message(Form.portfolio)
async def get_portfolio(message: Message, state: FSMContext):
    await state.update_data(portfolio=message.text)

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Разовое сотрудничество")],
            [KeyboardButton(text="Долгосрочное сотрудничество")]
        ],
        resize_keyboard=True
    )

    await message.answer("В каком формате вам интересно сотрудничество?", reply_markup=keyboard)
    await state.set_state(Form.cooperation_format)


@dp.message(Form.cooperation_format)
async def get_format(message: Message, state: FSMContext):
    await state.update_data(cooperation_format=message.text)
    await message.answer("Почему вам интересен творческий проект такого формата?")
    await state.set_state(Form.interest_reason)


@dp.message(Form.interest_reason)
async def get_reason(message: Message, state: FSMContext):
    await state.update_data(interest_reason=message.text)
    await message.answer("Представьте, что вы стали частью этого проекта. Каким вы видите его успех?")
    await state.set_state(Form.project_success)


@dp.message(Form.project_success)
async def finish(message: Message, state: FSMContext):
    await state.update_data(project_success=message.text)
    data = await state.get_data()

    text = f"""
📩 НОВАЯ ЗАЯВКА

👤 ФИО: {data['fio']}
🏙 Город: {data['city']}
📞 Контакт: {data['phone']}
💼 Сфера: {data['activity']}
📅 Опыт: {data['experience_years']} лет
🛠 Навыки: {data['skills']}
📂 Опыт проектов: {data['project_experience']}
🔗 Портфолио: {data['portfolio']}
🤝 Формат: {data['cooperation_format']}

💬 Почему интересно:
{data['interest_reason']}

🚀 Видение успеха:
{data['project_success']}
"""

    await bot.send_message(CHAT_ID, text)
    await message.answer("Спасибо! Ваша заявка отправлена ✅")

    await state.clear()


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
