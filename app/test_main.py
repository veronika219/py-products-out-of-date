from unittest.mock import patch, MagicMock
import datetime
import pytest

from app.main import outdated_products

# “Я не мокаю datetime через MagicMock,
# бо це ламає типи.
# Я створюю підклас datetime.date,
# який перевизначає today()
# і підміняю його в конкретному модулі через patch.”

class MyDate(datetime.date):
    _today = datetime.date(2022, 2, 10)
    @classmethod
    def today(cls) -> datetime.date:
        return cls._today


@pytest.fixture
def mock_date():
    with patch("app.main.datetime.date", MyDate):
        yield


@pytest.fixture
def test_products():
    return [
        {
            "name": "salmon",
            "expiration_date": datetime.date(2022, 2, 10),
            "price": 600
        },
        {
            "name": "chicken",
            "expiration_date": datetime.date(2022, 2, 5),
            "price": 120
        },
        {
            "name": "duck",
            "expiration_date": datetime.date(2022, 2, 1),
            "price": 160
        }
    ]

@pytest.mark.parametrize(
    "fake_date, expected",
    [
        (datetime.date(2022, 2, 11), ["salmon", "chicken", "duck"]),
        (datetime.date(2022, 2 ,6), ["chicken", "duck"]),
        (datetime.date(2022, 2, 2), ["duck"]),
        (datetime.date(2022, 2, 1), [])
    ]
)

def test_outdated_products(mock_date, test_products, fake_date, expected):
    MyDate._today = fake_date
    assert outdated_products(test_products) == expected

