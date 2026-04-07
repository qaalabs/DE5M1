## <mark>Learners report back on their database designs</mark>

### Core entities:

- Customer (customer_id, first_name, last_name, email, phone, address, region)
- Product (product_id, name, description, category_id, price, stock_quantity)
- Category (category_id, name) - pulled out to fix the "laptop vs Laptop" problem
- Order (order_id, customer_id, order_date, status, total_amount)
- OrderItem (order_item_id, order_id, product_id, quantity, unit_price)

### Key relationships:

- Customer → Order (one-to-many)
- Order → OrderItem (one-to-many)
- Product → OrderItem (one-to-many)
- Category → Product (one-to-many)
