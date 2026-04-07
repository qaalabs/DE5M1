# Database Design: Report Back

## Entities and Relationships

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

---

## DB Diagrams

```
Table Customer {
  customer_id int [pk, increment]
  first_name varchar
  last_name varchar
  email varchar
  phone varchar
  address varchar
  region varchar
}

Table Category {
  category_id int [pk, increment]
  name varchar
}

Table Product {
  product_id int [pk, increment]
  category_id int [ref: > Category.category_id]
  name varchar
  description varchar
  price decimal
  stock_quantity int
}

Table Order {
  order_id int [pk, increment]
  customer_id int [ref: > Customer.customer_id]
  order_date date
  status varchar
  total_amount decimal
}

Table OrderItem {
  order_item_id int [pk, increment]
  order_id int [ref: > Order.order_id]
  product_id int [ref: > Product.product_id]
  quantity int
  unit_price decimal
}
```
