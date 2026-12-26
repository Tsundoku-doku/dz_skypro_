import pytest

from src.masks import get_mask_card_number

#Правильность маскировки карты без пробелов
def test_mask_card_number_without_spaces(card_number_without_spaces, expected_card_mask):
    assert get_mask_card_number(card_number_without_spaces) == expected_card_mask


#Правильность маскировки карты с пробелами
def test_mask_card_with_spaces(card_number_with_spaces, expected_card_mask):
    assert get_mask_card_number(card_number_with_spaces) == expected_card_mask

