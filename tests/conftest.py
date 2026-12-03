import sqlite3
import pytest
from pathlib import Path
import requests


@pytest.fixture
def db():
    db_path = Path(__file__).parent.parent / "data" / "shop.db"

    connection = sqlite3.connect(
        f"file:{db_path.resolve().as_posix()}?mode=ro",
        uri=True
    )

    yield connection

    connection.close()


@pytest.fixture
def cart():
    base_url = "https://api.practicesoftwaretesting.com"

    response = requests.post(
        f"{base_url}/carts",
        json={},
        timeout=10
    )

    assert response.status_code in (200, 201)

    cart_id = response.json()["id"]

    yield cart_id

    requests.delete(
        f"{base_url}/carts/{cart_id}",
        timeout=10
    )