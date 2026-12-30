import pytest

from src.generatos import filter_by_currency


def test_filter_by_currency_returns_iterator(transactions_for_currency):
    """Функция возвращает итератор, а не список"""
    result = filter_by_currency(transactions_for_currency, "USD")
    assert hasattr(result, "__next__")


def test_filter_by_currency_filters_usd(transactions_for_currency):
    """Фильтрует транзакции в USD"""
    result = list(filter_by_currency(transactions_for_currency, "USD"))
    assert [t["id"] for t in result] == [1, 3, 5]


def test_filter_by_currency_filters_rub(transactions_for_currency):
    """Фильтрует транзакции в RUB"""
    result = list(filter_by_currency(transactions_for_currency, "RUB"))
    assert [t["id"] for t in result] == [2]

    @pytest.mark.parametrize("currency, expected_ids", [
        ("USD", [1, 3, 5]),
        ("RUB", [2]),
        ("EUR", [4]),
        ("GBP", []),
        ("", []),
    ])
    def test_filter_by_currency_various_currencies(
            transactions_for_currency, currency, expected_ids
    ):
        """Фильтрация для разных валют"""
        result = list(filter_by_currency(transactions_for_currency, currency))
        assert [t["id"] for t in result] == expected_ids

    def test_filter_by_currency_no_matches(transactions_for_currency):
        """Транзакций с такой валютой нет — пустой результат"""
        result = list(filter_by_currency(transactions_for_currency, "GBP"))
        assert result == []

    def test_filter_by_currency_empty_list():
        """Пустой список не вызывает ошибок"""
        result = list(filter_by_currency([], "USD"))
        assert result == []

    def test_filter_by_currency_next(transactions_for_currency):
        """Dыдаёт по одной транзакции."""
        gen = filter_by_currency(transactions_for_currency, "USD")
        assert next(gen)["id"] == 1
        assert next(gen)["id"] == 3
        assert next(gen)["id"] == 5


