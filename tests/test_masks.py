import pytest

from src.masks import get_mask_card_number

#Правильность маскировки карты без пробелов
def test_mask_card_number_without_spaces(card_number_without_spaces, expected_card_mask):
    assert get_mask_card_number(card_number_without_spaces) == expected_card_mask


#Правильность маскировки карты с пробелами
def test_mask_card_with_spaces(card_number_with_spaces, expected_card_mask):
    assert get_mask_card_number(card_number_with_spaces) == expected_card_mask


#Различные формы ввода данных: пробел в конце, пробел в начале, двойной пробел, неподходящая длина
@pytest.mark.parametrize("card_number, expected",[
    ("1234567890123456 ", "1234 56** **** 3456"),
    (" 1234567890123456", "1234 56** **** 3456"),
    ("1234  5678  9012  3456", "1234 56** **** 3456"),
    ("12345", "error"),
    ("12345678901234567", "error"),
    ("1234-5678-9012-3456", "error")

])
def test_mask_card_number_format_and_length(card_number, expected):
    assert get_mask_card_number(card_number) == expected


#Пустая срока
def test_mask_card_number_empty_string(empty_string):
    assert get_mask_card_number(empty_string) == "error"