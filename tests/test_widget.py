import pytest

from src.widget import mask_account_card


#Распознование типов маскировки
def test_recognize_card(card_info):
    assert mask_account_card(card_info) == "Visa Platinum 1234 56** **** 3456"


def test_recognize_account(account_info):
    assert mask_account_card(account_info) == "Счет **7890"


#Разные типы карт и счетов
@pytest.mark.parametrize("account_info, expected", [
    #карты
    ("Visa Platinum 1234567890123456", "Visa Platinum 1234 56** **** 3456"),
    ("MasterCard 1234567890123456", "MasterCard 1234 56** **** 3456"),
    ("Мир 1234567890123456", "Мир 1234 56** **** 3456"),
    ("Visa Gold 1234567890123456", "Visa Gold 1234 56** **** 3456"),
    ("Maestro 1234567890123456", "Maestro 1234 56** **** 3456"),
     #счета
     ("Счет 12345678901234567890", "Счет **7890"),
     ("Расчетный счет 12345678901234567890", "Расчетный счет **7890"),
      ("Накопительный счет 12345678901234567890", "Накопительный счет **7890"),
#номера с пробелами
      ("Visa Platinum 1234 5678 9012 3456", "Visa Platinum 1234 56** **** 3456"),
      ("Счет 1234 5678 9012 3456 7890", "Счет **7890")
])
def test_varios_tipe(account_info, expected):
    assert mask_account_card(account_info) == expected


#Некорректные данные и ошибки
@pytest.mark.parametrize("bad_input",[
    "",
    "  ",
    "Visa",
    "1234567890123456",
    "Visa 12345",
    "Visa 123456789012345"
    "Visa 1234567890123456789012",
    "Visa dfpdorjfnvur"
])
def test_mask_account_card_invalid_input(bad_input):
    result = mask_account_card(bad_input)
    assert isinstance(result, str)