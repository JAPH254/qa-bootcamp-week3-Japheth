import sqlite3
from pathlib import Path

import pytest
import requests


@pytest.fixture
def db():
    db_path = Path(__file__).parent.parent / "data" / "shop.db"

    connection = sqlite3.connect(
        f"file:{db_path.resolve().as_posix()}?mode=ro",
        uri=True,
    )

    yield connection

    connection.close()


@pytest.fixture
def cart():
    base_url = "https://api.practicesoftwaretesting.com"

    response = requests.post(
        f"{base_url}/carts",
        json={},
        timeout=10,
    )

    assert response.status_code in (200, 201), (
        f"Cart creation failed. "
        f"HTTP status: {response.status_code}. "
        f"Response: {response.text}"
    )

    cart_id = response.json()["id"]

    yield cart_id

    cleanup_response = requests.delete(
        f"{base_url}/carts/{cart_id}",
        timeout=10,
    )

    assert cleanup_response.status_code in (200, 204), (
        f"Cart cleanup failed. "
        f"HTTP status: {cleanup_response.status_code}. "
        f"Response: {cleanup_response.text}"
    )
