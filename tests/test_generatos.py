import pytest

from src.generatos import filter_by_currency, transaction_descriptions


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
        """Выдаёт по одной транзакции"""
        gen = filter_by_currency(transactions_for_currency, "USD")
        assert next(gen)["id"] == 1
        assert next(gen)["id"] == 3
        assert next(gen)["id"] == 5


def test_transaction_descriptions_returns_iterator(transactions_with_descriptions):
    """Функция возвращает итератор"""
    result = transaction_descriptions(transactions_with_descriptions)
    assert hasattr(result, "__next__")


def test_transaction_descriptions_all(transactions_with_descriptions):
    """Выдаёт описания всех транзакций по порядку"""
    result = list(transaction_descriptions(transactions_with_descriptions))
    assert result == [
        "Перевод организации",
        "Перевод со счета на счет",
        "Перевод с карты на карту",
    ]


def test_transaction_descriptions_next(transactions_with_descriptions):
    gen = transaction_descriptions(transactions_with_descriptions)
    assert next(gen) == "Перевод организации"
    assert next(gen) == "Перевод со счета на счет"

    @pytest.mark.parametrize("count", [0, 1, 2, 3])
    def test_transaction_descriptions_various_counts(transactions_with_descriptions, count):
        """Работает с разным количеством транзакций"""
        result = list(transaction_descriptions(transactions_with_descriptions[:count]))
        assert len(result) == count

    def test_transaction_descriptions_empty_list():
        """Пустой результат"""
        assert list(transaction_descriptions([])) == []
