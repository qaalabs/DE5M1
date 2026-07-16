# TechMart Database Design

## The Problem

TechMart's **Customer Orders Spreadsheet** spreadsheet looks like this:

- https://qaalabs.github.io/DE5M1/day1/messy_spreadsheet.html

## Major problems with this data:

- **Data Duplication**: Customer details repeated for every order
- **Inconsistent Formats**: Dates, categories, status values all different
- **Multiple Products per Row**: Can't properly track individual items
- **Missing Order IDs**: How do we track what belongs together?
- **No Data Integrity**: Same customer with different emails/phones
- **Hard to Query**: Try finding "all customers who bought gaming products"!
- **Storage Waste**: Repeating the same customer info hundreds of times
- **Update Nightmares**: Customer moves house = update 50+ rows!

---

## Your task

Answer the question: *How can we store this data in a relational database?*

### Step 1: Identify entities and relationships

1. Identify and make a list of the entities.
2. Using the list, make a list of entities and their relationships

### Step 2: Identifying the tables, columns, and relationships

1. Identify and make a list of the tables and columns that you think are needed
2. Decide what linking tables are needed, if any.

### Step 3: Create a diagram

1. Identify and make a list of the tables and columns needed to create a Logical Diagram from your Conceptual one.
2. Decide what linking tables are needed, if any.
3. Draw these tables, columns, and relations as a diagram.

!!! note 
    - Use whatever tool you prefer or have available
    - Ideally use crows foot style notation
    - Use paper if no tool is available

---

!!! abstract "K3: Data normalisation principles and the advantages they achieve in databases for data protection, redundancy, and inconsistent dependency."

