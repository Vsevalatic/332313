# bot.py
import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
import aiohttp
from aiohttp import web

# Импортируем наши файлы
from config import TOKEN
from keyboards import get_main_menu, get_subscription_menu

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Инициализация бота и диспетчера
bot = Bot(token=TOKEN)
dp = Dispatcher()

API_BASE_URL = "http://localhost:8000/api"
# ----- Обработчики команд и кнопок -----

# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: Message):
    user_id = message.from_user.id
    await save_user(user_id)

    welcome_text = (
        "👋 Добро пожаловать!\n\n"
        "Я бот колледжа. Здесь вы можете узнать:\n"
        "• Периоды зачисления\n"
        "• Даты выхода списков поступивших\n"
        "• Ссылку на сайт колледжа\n"
        "• Контактную информацию\n"
        "• Связаться с поддержкой\n\n"
        "Выберите интересующий вас раздел в меню ниже:"
    )

    await message.answer(welcome_text, reply_markup=get_main_menu())


async def save_user(user_id):
    async with aiohttp.ClientSession() as session:
        await session.post("http://localhost:8000/api/users", json={
            "telegram_id": user_id
        })
async def subscribe_user(user_id):
    async with aiohttp.ClientSession() as session:
        await session.post("http://localhost:8000/api/subscribe", json={
            "telegram_id": user_id
        })


async def unsubscribe_user(user_id):
    async with aiohttp.ClientSession() as session:
        await session.post("http://localhost:8000/api/unsubscribe", json={
            "telegram_id": user_id
        })

# Обработчик для кнопки "Период зачисления"
@dp.message(lambda message: message.text == "Период зачисления")
async def handle_period(message: Message):
    """Информация о периодах зачисления"""
    text = (
        "📅 *Периоды зачисления*\n\n"
        "• Прием документов: с 15 июня по 15 августа\n"
        "Более подробную информацию можно найти на сайте колледжа."
    )
    await message.answer(text, parse_mode="Markdown")


# Обработчик для кнопки "Когда будут списки поступивших"
@dp.message(lambda message: message.text == "Когда будут списки поступивших")
async def handle_lists(message: Message):
    """Информация о датах выхода списков"""
    text = (
        "📋 *Списки поступивших*\n\n"
        "Списки зачисленных публикуются:\n"
        "• Предварительные списки: 20 августа\n"
        "• Окончательные списки: 27 августа\n\n"
        "Следите за обновлениями на сайте колледжа!"
    )
    await message.answer(text, parse_mode="Markdown")


# Обработчик для кнопки "Сайт колледжа"
@dp.message(lambda message: message.text == "Сайт колледжа")
async def handle_website(message: Message):
    """Отправляет ссылку на сайт колледжа"""
    text = (
        "*Сайт колледжа*\n\n"
        "Официальный сайт: https://nttek.ru/\n\n"
        "На сайте вы можете найти:\n"
        "• Расписание занятий\n"
        "• Новости колледжа\n"
        "• Информацию для абитуриентов\n"
        "• Личные кабинеты студентов"
    )
    await message.answer(text, parse_mode="Markdown", disable_web_page_preview=True)


# Обработчик для кнопки "Контакты колледжа"
@dp.message(lambda message: message.text == "Контакты колледжа")
async def handle_contacts(message: Message):
    """Отправляет контактную информацию колледжа"""
    text = (
        "*Контакты колледжа*\n\n"
        "*Адрес:* г. Нижний Тагил, ул. Проспект Ленина, д. 2а\n\n"
        "*Приемная Директора:* +7 (3435) 41-79-63\n"
        "*Email:* info@nttek.ru\n"
        "*Телефон приемной комиссии:* +7 (3435) 41-75-58\n"
        "*Email:* enrollee@nttek.ru\n"
        "*Заместитель Директора по учебной работе:* +7 (3435) 41-81-32\n"
        "*Email:* dmitrieva.marina@nttek.ru"
    )
    await message.answer(text, parse_mode="Markdown")


# Обработчик для кнопки "Связаться с поддержкой"
@dp.message(lambda message: message.text == "Связаться с поддержкой")
async def handle_support(message: Message):
    """Отправляет информацию для связи с поддержкой"""
    text = (
        "В разработке"

    )

    # Добавляем клавиатуру с дополнительными кнопками
    from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

    support_keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Написать письмо")],
            [KeyboardButton(text="Заказать звонок")],
            [KeyboardButton(text="Вернуться в главное меню")]
        ],
        resize_keyboard=True
    )

    await message.answer(text, parse_mode="Markdown", reply_markup=support_keyboard)


# Обработчик для возврата в главное меню
@dp.message(lambda message: message.text == "Вернуться в главное меню")
async def back_to_main(message: Message):
    """Возвращает пользователя в главное меню"""
    await cmd_start(message)




@dp.message(lambda message: message.text == "Получать уведомление о зачислении")
async def open_subscription_menu(message: Message):
    await message.answer(
        "Настройка уведомлений",
        reply_markup=get_subscription_menu()
    )
@dp.message(lambda message: message.text == "Включить УВД")
async def enable_notifications(message: Message):
    user_id = message.from_user.id

    await subscribe_user(user_id)

    await message.answer(
        "Уведомления включены",
        reply_markup=get_subscription_menu()
    )

@dp.message(lambda message: message.text == "Отключить УВД")
async def disable_notifications(message: Message):
    user_id = message.from_user.id

    await unsubscribe_user(user_id)

    await message.answer(
        "Уведомления отключены",
        reply_markup=get_subscription_menu()
    )

@dp.message(lambda message: message.text == "Назад")
async def back_to_main(message: Message):
    await message.answer(
        "Главное меню",
        reply_markup=get_main_menu()
    )

# Обработчик для непонятных сообщений
@dp.message()
async def handle_unknown(message: Message):
    """Отвечает на сообщения, которые не распознаны ботом"""
    text = (
        "Я не совсем понимаю ваш запрос.\n"
        "Пожалуйста, воспользуйтесь кнопками меню ниже."
    )
    await message.answer(text)

# ----- Запуск бота -----
async def main():
    app = web.Application()
    app.router.add_post('/notify', notify)

    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "localhost", 8080)
    await site.start()

    print("Бот + API запущены")
    await dp.start_polling(bot)



# ----- API сервер -----

async def notify(request):
    try:
        data = await request.json()
        text = data.get("text", "Выложены списки!")

        print(f"Получен запрос на уведомление: {text}")

        # Получаем подписчиков из Laravel
        async with aiohttp.ClientSession() as session:
            async with session.get("http://127.0.0.1:8000/api/subscribers") as resp:
                if resp.status == 200:
                    users = await resp.json()
                    print(f"Найдено подписчиков: {len(users)}")
                else:
                    print(f"Ошибка API: {resp.status}")
                    users = []

        # Отправляем сообщения
        if users:
            for user in users:
                try:
                    telegram_id = user.get('telegram_id')
                    if telegram_id:
                        await bot.send_message(telegram_id, text)
                        print(f"Отправлено {telegram_id}")
                        await asyncio.sleep(0.1)  # Задержка, чтобы не спамить
                except Exception as e:
                    print(f"Ошибка отправки {user.get('telegram_id')}: {e}")
        else:
            print("⚠️ Нет подписчиков для уведомления")

        return web.json_response({"status": "ok", "sent": len(users)})

    except Exception as e:
        print(f"❌ Ошибка в notify: {e}")
        return web.json_response({"status": "error", "message": str(e)}, status=500)

async def safe_send_message(chat_id, text):
    try:
        await bot.send_message(chat_id, text)
    except Exception as e:
        print(f"Error sending to {chat_id}: {e}")


if __name__ == "__main__":
    asyncio.run(main())