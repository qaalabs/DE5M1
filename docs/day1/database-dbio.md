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

```mermaid
erDiagram
    CUSTOMER {
        int customer_id PK
        string first_name
        string last_name
        string email
        string phone
        string address
        string region
    }
    CATEGORY {
        int category_id PK
        string name
    }
    PRODUCT {
        int product_id PK
        int category_id FK
        string name
        string description
        decimal price
        int stock_quantity
    }
    ORDER {
        int order_id PK
        int customer_id FK
        date order_date
        string status
        decimal total_amount
    }
    ORDER_ITEM {
        int order_item_id PK
        int order_id FK
        int product_id FK
        int quantity
        decimal unit_price
    }

    CUSTOMER ||--o{ ORDER : places
    ORDER ||--o{ ORDER_ITEM : contains
    PRODUCT ||--o{ ORDER_ITEM : "ordered in"
    CATEGORY ||--o{ PRODUCT : contains
```
