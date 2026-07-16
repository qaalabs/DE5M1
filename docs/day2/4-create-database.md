# SQL Demonstration

**Goal:** See the database design implemented in SQL and run queries

## Part 1: Creating the Database

### What You'll See

1. Open SQL Server Management Studio (SSMS)
2. Run the `database.sql` script
3. Show the tables being created

### Watch For
- How your entity designs become CREATE TABLE statements
- Primary keys being defined
- Foreign keys creating relationships
- Sample data being inserted

### The Tables Created
- Categories
- Products
- Customers
- Orders
- OrderItems

---

## Part 2: View the ERD

### What You'll See

SSMS can generate a visual diagram showing:

- All tables as boxes
- Columns inside each table
- Lines showing relationships
- Primary/Foreign key connections

**Compare this to your designs from Session 1!**

---

## Part 3: Running Queries

### Your Task

You will see `queries.sql` file in your GitHub repo with pre-written queries.

**Your job:** Run each query and understand what it does.

### Queries You'll Run

#### Query 1: View All Products
```sql
SELECT * FROM Products;
```
**What it shows:** Every product in the database

---

#### Query 2: Products Under £100
```sql
SELECT ProductName, Price, Brand 
FROM Products 
WHERE Price < 100;
```
**What it shows:** Affordable products for budget customers

---

#### Query 3: Products by Category
```sql
SELECT c.CategoryName, COUNT(p.ProductID) as ProductCount
FROM Categories c
LEFT JOIN Products p ON c.CategoryID = p.CategoryID
GROUP BY c.CategoryName;
```
**What it shows:** How many products in each category

---

#### Query 4: Customer Orders
```sql
SELECT 
    c.FirstName + ' ' + c.LastName as CustomerName,
    o.OrderDate,
    o.TotalAmount,
    o.OrderStatus
FROM Customers c
JOIN Orders o ON c.CustomerID = o.CustomerID
ORDER BY o.OrderDate DESC;
```
**What it shows:** Who ordered what and when

---

#### Query 5: Top-Selling Products
```sql
SELECT 
    p.ProductName,
    p.Brand,
    SUM(oi.Quantity) as TotalSold,
    SUM(oi.Quantity * oi.UnitPrice) as Revenue
FROM Products p
JOIN OrderItems oi ON p.ProductID = oi.ProductID
GROUP BY p.ProductName, p.Brand
ORDER BY TotalSold DESC;
```
**What it shows:** Best-selling products and revenue generated

---

#### Query 6: Customer Spending Summary
```sql
SELECT 
    c.FirstName + ' ' + c.LastName as CustomerName,
    c.City,
    COUNT(o.OrderID) as OrderCount,
    SUM(o.TotalAmount) as TotalSpent
FROM Customers c
LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.FirstName, c.LastName, c.City
ORDER BY TotalSpent DESC;
```
**What it shows:** Best customers by spending

---

### For Each Query, Ask Yourself:

**What business question does this answer?**

- Why would TechMart want to know this?

**Which tables are being used?**

- Notice how tables are joined together

**Could you answer this from the messy spreadsheet?**

- Would it be easy or hard?

---

## Key SQL Concepts

### SELECT Statement
Gets data from tables

### WHERE Clause
Filters data based on conditions

### JOIN
Combines data from multiple tables using relationships

### GROUP BY
Groups rows together for calculations (COUNT, SUM, etc.)

### ORDER BY
Sorts results

---

!!! abstract "S12: Maintain a working knowledge of data use cases within organisations."
