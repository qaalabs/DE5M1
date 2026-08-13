# Breakout Activity 3: Add Columns & Relationships

## Step 1: For each entity, decide:

**What columns (fields) does it need?**
   
**What data type for each column?**

- TEXT (for words/names)
- NUMBER (for prices, quantities, IDs)
- DATE (for dates)
   
**What's the unique identifier?**

- What makes each record unique?
- Example: CustomerID, ProductID
- Add this as a Primary Key (`PK`) to your diagram

**How do your entities connect?**

- Which table needs to reference which other table?
- Example: Orders connect to Customers
- Add this as a Foreign Key (`FK`) to your diagram

## Step 2: Draw the Entity Relationship Diagram

- Draw the ERD for all the entities you have identified. 
- Include all relevant attributes
- Make sure each entity has a Primary Key (`PK`)
- Include the Foreign Key relationships - as well as the cardinality (e.g. one-to-one; one-to-many)

Use [Mermaid](../day1/create-diagram.md) in **HedgeDoc** to draw your Entity Relationship Diagram (ERD)

**For example:**

```text
 ```mermaid
 erDiagram
    AUTHOR {
        int author_id PK
        string name
    }
    BOOK {
        int book_id PK
        int author_id FK
        string title
    }
    AUTHOR ||--o{ BOOK : writes
 ```
```

!!! note "Be prepared to share your diagram with the class."

---

## Key Concepts

### Normalisation
Separating data into multiple related tables to:

- Prevent duplicate data
- Make updates easier
- Reduce errors
- Improve data integrity

### Primary Key
A unique identifier for each record in a table

- Example: CustomerID, ProductID, OrderID

### Foreign Key
A column that references the primary key in another table

- Creates relationships between tables
- Example: Orders table has CustomerID (foreign key) that references Customers table

### Entity-Relationship Diagram (ERD)
A visual representation showing:

- Tables (entities)
- Columns (attributes)
- Relationships between tables

---

!!! abstract "K3: Data normalisation principles and the advantages they achieve in databases for data protection, redundancy, and inconsistent dependency."

