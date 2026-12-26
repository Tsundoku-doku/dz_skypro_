import pytest


@pytest.fixture
def card_number_without_spaces():
    return "1234567891234567"


@pytest.fixture
def card_number_with_spaces():
    return "1234 5678 9123 4567"

@pytest.fixture
def expected_card_mask():
    return "1234 56** **** 4567"


@pytest.fixture
def empty_string():
    return ""