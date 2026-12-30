from src.masks import get_mask_account, get_mask_card_number


def mask_account_card(account_info: str) -> str:
    """Обрабатывает информацию о карте или счёте и возвращает строку с замаскированным номером"""
    # Разбиваем на части
    parts = account_info.split()
    if not parts:
        return "error"

    # Определяем, где название, где номер
    name_parts = []
    number_parts = []
    seen_digit = False

    for part in parts:
        if not seen_digit and not part.isdigit():
            name_parts.append(part)
        else:
            seen_digit = True
            number_parts.append(part)

    name = " ".join(name_parts)
    number = "".join(number_parts)

    # Если в номере 20 цифр - счет, 16 - карта, остальное - ошибка
    if len(number) == 20:
        masked = get_mask_account(number)
    else:
        masked = get_mask_card_number(number)

    # Склеиваем все вместе
    return name + " " + masked


""" Функция, которая выводит дату """


def get_date(date: str) -> str:
    # Разбиваем на время и дату
    date_time = date.split("T")
    date_part = date_time[0]

    # Разбиваем по дефису на части
    parts = date_part.split("-")
    # Если частей не 3, то дата не корректная
    if len(parts) != 3:
        return "error"
    year = parts[0]
    month = parts[1]
    day = parts[2]

    return day + "." + month + "." + year
