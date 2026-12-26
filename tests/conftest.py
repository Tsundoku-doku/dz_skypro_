import pytest

#Для номера карты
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


#Для номера счета
@pytest.fixture
def account_number_without_spaces():
    return "12345678901234567890"


@pytest.fixture
def account_number_with_spaces():
    return "1234 5678 9012 3456 7890"

@pytest.fixture
def expected_mask_account():
    return ("**7890")


#Для mask_account_card
@pytest.fixture
def card_info():
    return "Visa Platinum 1234567890123456"


@pytest.fixture
def account_info():
    return "Счет 12345678901234567890"


#Для даты
@pytest.fixture
def date_with_time():
    return "2026-03-15T10:30:00"


@pytest.fixture
def date_without_time():
    return "2026-03-15"

@pytest.fixture
def expected_date():
    return "15.03.2026"