import pytest

from src.widget import get_date, mask_account_card

"""Тестирование mask_account_card."""


# Распознавание типов маскировки
def test_recognize_card(card_info):
    assert mask_account_card(card_info) == "Visa Platinum 1234 56** **** 3456"


def test_recognize_account(account_info):
    assert mask_account_card(account_info) == "Счет **7890"


# Разные типы карт и счетов
@pytest.mark.parametrize(
    "account_info, expected",
    [
        # карты
        ("Visa Platinum 1234567890123456", "Visa Platinum 1234 56** **** 3456"),
        ("MasterCard 1234567890123456", "MasterCard 1234 56** **** 3456"),
        ("Мир 1234567890123456", "Мир 1234 56** **** 3456"),
        ("Visa Gold 1234567890123456", "Visa Gold 1234 56** **** 3456"),
        ("Maestro 1234567890123456", "Maestro 1234 56** **** 3456"),
        # счета
        ("Счет 12345678901234567890", "Счет **7890"),
        ("Расчетный счет 12345678901234567890", "Расчетный счет **7890"),
        ("Накопительный счет 12345678901234567890", "Накопительный счет **7890"),
        # номера с пробелами
        ("Visa Platinum 1234 5678 9012 3456", "Visa Platinum 1234 56** **** 3456"),
        ("Счет 1234 5678 9012 3456 7890", "Счет **7890"),
    ],
)
def test_varios_tipe(account_info, expected):
    assert mask_account_card(account_info) == expected


# Некорректные данные и ошибки
@pytest.mark.parametrize(
    "bad_input",
    [
        "",
        "  ",
        "Visa",
        "1234567890123456",
        "Visa 12345",
        "Visa 123456789012345",
        "Visa 1234567890123456789012",
        "Visa dfpdorjfnvur",
    ],
)
def test_mask_account_card_invalid_input(bad_input):
    result = mask_account_card(bad_input)
    assert isinstance(result, str)


"""Тестирование функции даты."""


# Преобразование даты
def test_get_date_with_time(date_with_time, expected_date):
    assert get_date(date_with_time) == expected_date


def test_get_date_without_time(date_without_time, expected_date):
    assert get_date(date_without_time) == expected_date


# Разные форматы
@pytest.mark.parametrize(
    "date_input, expected",
    [
        ("2024-03-15T10:30:00", "15.03.2024"),
        ("2024-03-15T00:00:00", "15.03.2024"),
        ("2024-03-15T23:59:59", "15.03.2024"),
        ("2024-01-01T00:00:00", "01.01.2024"),
        ("2024-12-31T23:59:59", "31.12.2024"),
        ("2024-02-29T12:00:00", "29.02.2024"),
        ("2024-3-5T10:30:00", "5.3.2024"),
        ("2024-03-15T10:30:00.123456", "15.03.2024"),
        ("2024-03-15T10:30:00+03:00", "15.03.2024"),
        ("2024-03-15T10:30:00Z", "15.03.2024"),
        ("2024-03-15T10:30", "15.03.2024"),
    ],
)
def test_get_date_various_formats(date_input, expected):
    assert get_date(date_input) == expected


# Дата не введена
@pytest.mark.parametrize(
    "no_date_input",
    [
        "",
        "   ",
        "T10:30:00",
    ],
)
def test_get_date_no_date(no_date_input):
    result = get_date(no_date_input)
    assert isinstance(result, str)
