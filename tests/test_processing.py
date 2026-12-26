import pytest

from src.processing import filter_by_state, sort_by_date


# Фильтрация по заданному статусу
def test_filter_by_state_default(operations_list, executed_operations):
    assert filter_by_state(operations_list) == executed_operations


def test_filter_by_state_custom(operations_list):
    result = filter_by_state(operations_list, "PENDING")
    assert result == [{"id": 2, "state": "PENDING", "amount": 200}]


# Отсутствие словарей с указанным статусом
@pytest.mark.parametrize(
    "state",
    [
        "UNKNOWN",
        "COMPLETED",
        "",
        "executed",
    ],
)
def test_filter_by_state_no_matches(operations_list, state):
    assert filter_by_state(operations_list, state) == []

    def test_filter_by_state_empty_list():
        assert filter_by_state([]) == []


# Параметризация для различных значений статуса
@pytest.mark.parametrize(
    "state, expected_ids",
    [
        ("EXECUTED", [1, 3, 5]),
        ("PENDING", [2]),
        ("CANCELED", [4]),
        ("UNKNOWN", []),
        ("", []),
        ("executed", []),
    ],
)
def test_filter_by_state_various_states(operations_list, state, expected_ids):
    result = filter_by_state(operations_list, state)
    assert [op["id"] for op in result] == expected_ids


# Сортировка по убыванию и возрастанию
def test_sort_by_date_descending(operations_with_dates):
    result = sort_by_date(operations_with_dates)
    dates = [op["date"] for op in result]
    assert dates == sorted(dates, reverse=True)


def test_sort_by_date_ascending(operations_with_dates):
    result = sort_by_date(operations_with_dates, reverse=False)
    dates = [op["date"] for op in result]
    assert dates == sorted(dates)


def test_sort_by_date_descending_explicit(operations_with_dates):
    result = sort_by_date(operations_with_dates, reverse=True)
    dates = [op["date"] for op in result]
    assert dates == sorted(dates, reverse=True)


# Одинаковые даты
def test_sort_by_date_same_dates(operations_with_same_dates):
    result = sort_by_date(operations_with_same_dates)
    assert result == operations_with_same_dates


def test_sort_by_date_same_dates_ascending(operations_with_same_dates):
    result = sort_by_date(operations_with_same_dates, reverse=False)
    assert result == operations_with_same_dates


# Некорректные и нестандартные форматы дат
@pytest.mark.parametrize(
    "operations, expected_ids",
    [
        (
            [
                {"id": 1, "date": "2024-3-5T10:30:00"},
                {"id": 2, "date": "2024-03-15T10:30:00"},
            ],
            [1, 2],
        ),
        # без времени
        (
            [
                {"id": 1, "date": "2024-03-15"},
                {"id": 2, "date": "2024-01-20"},
            ],
            [1, 2],
        ),
        # пустые строчки
        (
            [
                {"id": 1, "date": ""},
                {"id": 2, "date": "2024-03-15T10:30:00"},
            ],
            [2, 1],
        ),
    ],
)
def test_sort_by_date_nonstandard_formats(operations, expected_ids):
    result = sort_by_date(operations)
    assert [op["id"] for op in result] == expected_ids


@pytest.mark.parametrize(
    "bad_operations",
    [
        [{"id": 1}],
        [{"id": 1, "date": None}],
        [{"id": 1, "date": 12345}],
    ],
)
def test_sort_by_date_invalid_data(bad_operations):
    try:
        result = sort_by_date(bad_operations)
        assert isinstance(result, list)
    except (KeyError, TypeError):
        # Ожидаемые исключения при некорректных данных
        pass
