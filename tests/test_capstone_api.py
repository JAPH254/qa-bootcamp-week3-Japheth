
import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"

PRODUCT_ID = "01M97DZNC84ZFC8AMKWVSZX9RQ"


def test_adding_nonexistent_product_returns_404(cart):
    invalid_product_id = "nonexistent-product-id"

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": invalid_product_id,
            "quantity": 1,
        },
        timeout=10,
    )

    assert response.status_code == 404

    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10,
    )

    assert cart_response.status_code == 200

    assert invalid_product_id not in str(cart_response.json())


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Observed API contract discrepancy: updating a product "
        "that is not in the cart returns HTTP 200 instead of "
        "the expected HTTP 404 response."
    ),
)
def test_updating_product_not_in_cart_returns_404(cart):
    response = requests.put(
        f"{BASE_URL}/carts/{cart}/product/quantity",
        json={
            "product_id": PRODUCT_ID,
            "quantity": 2,
        },
        timeout=10,
    )

    assert response.status_code == 404

    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10,
    )

    assert cart_response.status_code == 200

    assert PRODUCT_ID not in str(cart_response.json())
