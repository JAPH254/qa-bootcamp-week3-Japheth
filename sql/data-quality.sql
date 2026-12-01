-- Rule 1: Every order must belong to an existing customer
SELECT o.id, o.customer_id
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.id
WHERE c.id IS NULL;


-- Rule 2: Customer emails must be unique
SELECT email, COUNT(*) AS duplicate_count
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;


-- Rule 3: Every order item must have a quantity of at least 1
SELECT *
FROM order_items
WHERE quantity < 1;


-- Rule 4: No product should have negative stock
SELECT *
FROM products
WHERE stock < 0;


-- Rule 5: Every order must have at least one order item
SELECT o.id
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.id
WHERE oi.order_id IS NULL;