import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
PRODUCT_ID = "01M8VGWRBM2XM6Z707VTTZ0GYS"
HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}

def test_add_product_to_cart(cart):
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": PRODUCT_ID,
            "quantity": 1
        },
        timeout=10
    )

    assert response.status_code in (200, 201)

    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert cart_response.status_code == 200

    cart_data = cart_response.json()

    assert PRODUCT_ID in str(cart_data)

def test_missing_quantity_is_rejected(cart):
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": PRODUCT_ID
        },
        headers=HEADERS,
        timeout=10
    )

    print("Status:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 422

    response_data = response.json()

    assert "quantity" in str(response_data).lower()