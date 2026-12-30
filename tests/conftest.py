import pytest


# Для номера карты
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


# Для номера счета
@pytest.fixture
def account_number_without_spaces():
    return "12345678901234567890"


@pytest.fixture
def account_number_with_spaces():
    return "1234 5678 9012 3456 7890"


@pytest.fixture
def expected_mask_account():
    return "**7890"


# Для mask_account_card
@pytest.fixture
def card_info():
    return "Visa Platinum 1234567890123456"


@pytest.fixture
def account_info():
    return "Счет 12345678901234567890"


# Для даты
@pytest.fixture
def date_with_time():
    return "2026-03-15T10:30:00"


@pytest.fixture
def date_without_time():
    return "2026-03-15"


@pytest.fixture
def expected_date():
    return "15.03.2026"


# Для filter_by_state
@pytest.fixture
def operations_list():
    """Список операций с разными статусами."""
    return [
        {"id": 1, "state": "EXECUTED", "amount": 100},
        {"id": 2, "state": "PENDING", "amount": 200},
        {"id": 3, "state": "EXECUTED", "amount": 300},
        {"id": 4, "state": "CANCELED", "amount": 400},
        {"id": 5, "state": "EXECUTED", "amount": 500},
    ]


@pytest.fixture
def executed_operations():
    """Ожидаемый результат фильтрации по статусу EXECUTED."""
    return [
        {"id": 1, "state": "EXECUTED", "amount": 100},
        {"id": 3, "state": "EXECUTED", "amount": 300},
        {"id": 5, "state": "EXECUTED", "amount": 500},
    ]


# Для sort_by_date
@pytest.fixture
def operations_with_dates():
    """Список операций с разными датами."""
    return [
        {"id": 1, "date": "2024-03-15T10:30:00"},
        {"id": 2, "date": "2024-01-20T08:00:00"},
        {"id": 3, "date": "2024-12-01T23:59:59"},
        {"id": 4, "date": "2024-06-10T12:00:00"},
        {"id": 5, "date": "2024-09-05T18:45:00"},
    ]


@pytest.fixture
def operations_with_same_dates():
    """Список операций с одинаковыми датами."""
    return [
        {"id": 1, "date": "2024-03-15T10:30:00"},
        {"id": 2, "date": "2024-03-15T10:30:00"},
        {"id": 3, "date": "2024-03-15T10:30:00"},
    ]


@pytest.fixture
def transactions_for_currency():
    """Транзакции с разными валютами."""
    return [
        {"id": 1, "operationAmount": {"currency": {"code": "USD"}}},
        {"id": 2, "operationAmount": {"currency": {"code": "RUB"}}},
        {"id": 3, "operationAmount": {"currency": {"code": "USD"}}},
        {"id": 4, "operationAmount": {"currency": {"code": "EUR"}}},
        {"id": 5, "operationAmount": {"currency": {"code": "USD"}}},
    ]


@pytest.fixture
def transactions_with_descriptions():
    return [
        {"description": "Перевод организации"},
        {"description": "Перевод со счета на счет"},
        {"description": "Перевод с карты на карту"},
    ]
