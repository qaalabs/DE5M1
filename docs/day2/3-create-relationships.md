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

**How do your 2 entities connect?**

- Which table needs to reference the other?
- Example: Orders connect to Customers

## Step 2: Draw you Enity Relationship Diagram

Use `draw.io` or MS Visio (or any other tool) to draw your Enity Relationship Diagram (ERD)

*Be prepared to share your diagram with the class.*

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
