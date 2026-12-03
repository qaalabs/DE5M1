## SQL Demonstration

### Part 1: Creating the Database

1. Open SQL Server Management Studio (SSMS)
2. Run the `sql/database.sql` script
3. Show the tables being created

### Part 2: View the ERD

- Use SSMS to generate an ERD diagram
- Compare it with the ERDs the groups just presented at ERD-RB

### Part 3: Run the queries

Open `sql/queries.sql` and run each query in turn. Learners aren't writing SQL yet (that's Module 2) - the point is that the design makes TechMart's business questions easy to answer.

**Basic queries** - one table at a time

1. All products - `SELECT *` on one table
2. Products under £100 - filtering with `WHERE`
3. Products per category - only works because categories are their own table, not "laptop vs Laptop vs laptops"

**Join queries** - the relationships doing the work

1. Customer orders - Customers joined to Orders on `CustomerID`
2. Top-selling products - only possible because of `OrderItems`; the messy CSV squeezed several products into one row
3. Customer purchase summary - one customer record, however many orders they place
4. Orders with product details - all five tables joined; follow the foreign keys from the ERD

Keep tying each query back to the problems they found in the messy CSV this morning.
