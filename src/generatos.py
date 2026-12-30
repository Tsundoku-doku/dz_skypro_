from typing import Generator, Iterator


def filter_by_currency(transactions: list[dict], currency_code: str) -> Generator[dict, None, None]:
    """Возвращает итератор транзакций с указанной валютой"""
    for transaction in transactions:
        if transaction["operationAmount"]["currency"]["code"] == currency_code:
            yield transaction


def transaction_descriptions(transactions: list[dict]) -> Iterator[str]:
    """Возвращает генератор описаний транзакций"""
    for transaction in transactions:
        yield transaction["description"]


def card_number_generator(start: int, end: int) -> Iterator[str]:
    """Генератор номеров банковских карт в заданном диапазоне."""
    for number in range(start, end + 1):
        card = str(number)
        for _ in range(16 - len(card)):
            card = "0" + card
        yield card[:4] + " " + card[4:8] + " " + card[8:12] + " " + card[12:]
