
import pytest


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known data-quality defect: some orders reference "
        "customer IDs that do not exist."
    ),
)
def test_every_order_belongs_to_existing_customer(db):
    cursor = db.cursor()

    cursor.execute("""
        SELECT o.id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE c.id IS NULL;
    """)

    orphan_orders = cursor.fetchall()

    assert len(orphan_orders) == 0, (
        f"Found {len(orphan_orders)} orders referencing "
        "non-existent customers"
    )


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known data-quality defect: duplicate email addresses "
        "exist in the customers table."
    ),
)
def test_customer_emails_are_unique(db):
    cursor = db.cursor()

    cursor.execute("""
        SELECT email, COUNT(*) AS duplicate_count
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1;
    """)

    duplicate_emails = cursor.fetchall()

    assert len(duplicate_emails) == 0, (
        f"Found {len(duplicate_emails)} duplicate customer email groups"
    )


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known data-quality defect: some order item quantities "
        "are zero or negative."
    ),
)
def test_order_item_quantity_is_at_least_one(db):
    cursor = db.cursor()

    cursor.execute("""
        SELECT *
        FROM order_items
        WHERE quantity < 1;
    """)

    invalid_items = cursor.fetchall()

    assert len(invalid_items) == 0, (
        f"Found {len(invalid_items)} order items with quantity below 1"
    )


def test_products_do_not_have_negative_stock(db):
    cursor = db.cursor()

    cursor.execute("""
        SELECT *
        FROM products
        WHERE stock < 0;
    """)

    invalid_products = cursor.fetchall()

    assert len(invalid_products) == 0, (
        f"Found {len(invalid_products)} products with negative stock"
    )


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known data-quality defect: some orders do not have "
        "any associated order items."
    ),
)
def test_every_order_has_at_least_one_item(db):
    cursor = db.cursor()

    cursor.execute("""
        SELECT o.id
        FROM orders o
        LEFT JOIN order_items oi ON oi.order_id = o.id
        WHERE oi.order_id IS NULL;
    """)

    empty_orders = cursor.fetchall()

    assert len(empty_orders) == 0, (
        f"Found {len(empty_orders)} orders without order items"
    )
