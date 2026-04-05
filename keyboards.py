from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def get_main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Период зачисления")],
            [KeyboardButton(text="Когда будут списки поступивших")],
            [KeyboardButton(text="Сайт колледжа")],
            [KeyboardButton(text="Контакты колледжа")],
            [KeyboardButton(text="Получать уведомление о зачислении")]
        ],
        resize_keyboard=True
    )


def get_subscription_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Включить УВД")],
            [KeyboardButton(text="Отключить УВД")],
            [KeyboardButton(text="Назад")]
        ],
        resize_keyboard=True
    )