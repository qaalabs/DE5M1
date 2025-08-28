# Session 2: Python for Data Processing - TechMart Data Cleaning
# 70 minutes total: 15 min overview + 40 min hands-on + 15 min database connection

import pandas as pd
import numpy as np
import sqlalchemy as sa
from sqlalchemy import create_engine

# =============================================================================
# PART 1: LOAD AND EXPLORE THE MESSY DATA (Demo - 10 mins)
# =============================================================================

# Load the messy TechMart data
df = pd.read_csv('orders_march_2024.csv')

# Initial exploration - show these during demo
print("=== INITIAL DATA EXPLORATION ===")
print(f"Shape: {df.shape}")
print(f"\nColumns: {df.columns.tolist()}")
print(f"\nFirst few rows:")
print(df.head())

print(f"\nData types:")
print(df.dtypes)

print(f"\nMissing values:")
print(df.isnull().sum())

print(f"\nUnique categories:")
print(df['Category'].value_counts())

# =============================================================================
# PART 2: DATA CLEANING CHALLENGES (40 mins - Breakout Pairs)
# =============================================================================

# CHALLENGE 1: Fix Inconsistent Categories (8 mins)
# Problem: "laptop", "Laptop", "laptops", "phone", "smartphone", etc.

print("\n=== CHALLENGE 1: STANDARDISE CATEGORIES ===")
print("Current categories:", df['Category'].unique())

# TODO: Create a mapping dictionary and standardise categories
# Hint: Use .str.lower() and .replace() or create a mapping dictionary

category_mapping = {
    # YOUR CODE HERE - create mappings like 'laptop': 'Laptops'
}

# Apply the mapping
# df['Category_Clean'] = df['Category'].str.lower().map(category_mapping)

print("After cleaning:", df['Category_Clean'].value_counts())

# =============================================================================

# CHALLENGE 2: Clean Price Data (8 mins)
# Problem: Mixed formats "£1299.99", "749.99", "£649.99 + £89.99"

print("\n=== CHALLENGE 2: CLEAN PRICE DATA ===")
print("Sample price formats:")
print(df['Price'].head(10))

def clean_price(price_str):
    """
    Clean price strings to extract numeric values
    Handle formats like: "£1299.99", "749.99", "£649.99 + £89.99"
    """
    if pd.isna(price_str):
        return None
    
    # YOUR CODE HERE
    # Hints: 
    # - Remove £ symbols
    # - Handle "+" for multiple prices (take first one or sum them?)
    # - Convert to float
    # - Handle negative prices (returns)
    
    return float(price_str)

# Apply price cleaning
# df['Price_Clean'] = df['Price'].apply(clean_price)

# =============================================================================

# CHALLENGE 3: Standardise Date Formats (8 mins)
# Problem: "01/03/2024", "2/3/24", "03-03-2024", "March 2024"

print("\n=== CHALLENGE 3: STANDARDISE DATES ===")
print("Sample date formats:")
print(df['Order Date'].unique())

def clean_date(date_str):
    """
    Convert various date formats to standard datetime
    """
    if pd.isna(date_str):
        return None
    
    # YOUR CODE HERE
    # Hints:
    # - Use pd.to_datetime() with errors='coerce'
    # - Handle "March 2024" format specially
    # - Set a default day if missing
    
    return pd.to_datetime(date_str, errors='coerce')

# Apply date cleaning
# df['Order_Date_Clean'] = df['Order Date'].apply(clean_date)

# =============================================================================

# CHALLENGE 4: Handle Multi-Product Rows (10 mins)
# Problem: "HP Pavilion 15, Logitech MX Master 3" in one row

print("\n=== CHALLENGE 4: SPLIT MULTI-PRODUCT ROWS ===")

# Find rows with multiple products (look for commas in Product column)
multi_product_mask = df['Product'].str.contains(',', na=False)
print(f"Rows with multiple products: {multi_product_mask.sum()}")
print(df[multi_product_mask][['Order ID', 'Product', 'Price', 'Qty']])

def split_multi_product_rows(df):
    """
    Split rows with multiple products into separate rows
    This is complex - handle carefully!
    """
    # YOUR CODE HERE
    # This is the trickiest challenge
    # Hints:
    # - Identify rows with commas
    # - Split product names, brands, prices, quantities
    # - Create new rows for each product
    # - Maintain other order information
    
    return df

# Apply multi-product splitting
# df_clean = split_multi_product_rows(df)

# =============================================================================

# CHALLENGE 5: Identify Duplicate Customers (6 mins)
# Problem: Same customers with different email formats, phone numbers

print("\n=== CHALLENGE 5: IDENTIFY DUPLICATE CUSTOMERS ===")

# Find potential duplicates by name
name_counts = df['Customer Name'].value_counts()
potential_duplicates = name_counts[name_counts > 1]
print("Potential duplicate customers:")
print(potential_duplicates)

# Look at the duplicate records
for name in potential_duplicates.index:
    print(f"\n--- {name} ---")
    duplicate_records = df[df['Customer Name'] == name][['Customer Name', 'Email', 'Phone']]
    print(duplicate_records)

# Create a function to identify and flag duplicates
def flag_customer_duplicates(df):
    """
    Flag rows that appear to be the same customer with different contact details
    """
    # YOUR CODE HERE
    # Hints:
    # - Group by customer name
    # - Check for different emails/phones for same name
    # - Create a 'Duplicate_Flag' column
    
    return df

# =============================================================================
# SOLUTION TEMPLATES (For your teaching reference)
# =============================================================================

# SOLUTION 1: Categories
category_mapping_solution = {
    'laptop': 'Laptops',
    'laptops': 'Laptops', 
    'phone': 'Smartphones',
    'smartphone': 'Smartphones',
    'accessories': 'Accessories',
    'accessory': 'Accessories',
    'gaming': 'Gaming',
    'tablet': 'Tablets',
    'tablets': 'Tablets'
}

# SOLUTION 2: Prices
def clean_price_solution(price_str):
    if pd.isna(price_str):
        return None
    
    # Remove £ and spaces
    cleaned = str(price_str).replace('£', '').replace(' ', '')
    
    # Handle additions (take first price for simplicity)
    if '+' in cleaned:
        cleaned = cleaned.split('+')[0]
    
    # Handle negative (returns)
    try:
        return float(cleaned)
    except:
        return None

# SOLUTION 3: Dates
def clean_date_solution(date_str):
    if pd.isna(date_str):
        return None
    
    # Handle "March 2024" format
    if 'March 2024' in str(date_str):
        return pd.to_datetime('2024-03-01')
    
    # Try to parse other formats
    return pd.to_datetime(date_str, dayfirst=True, errors='coerce')

# =============================================================================
# PART 3: DATABASE CONNECTION (15 mins)
# =============================================================================

print("\n=== CONNECTING TO DATABASE ===")

# Database connection string for SQL Server
# Update with your actual server details
connection_string = "mssql+pyodbc://server/TechMart?driver=ODBC+Driver+17+for+SQL+Server"

def connect_to_database():
    """
    Connect to the TechMart database they created in Session 1
    """
    try:
        engine = create_engine(connection_string)
        print("✓ Connected to TechMart database")
        return engine
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return None

# Load their original SQL data to compare
def load_sql_data(engine):
    """
    Load data from their SQL database for comparison
    """
    query = """
    SELECT c.FirstName + ' ' + c.LastName as CustomerName,
           p.ProductName, p.Price, o.OrderDate
    FROM Orders o
    JOIN Customers c ON o.CustomerID = c.CustomerID  
    JOIN OrderItems oi ON o.OrderID = oi.OrderID
    JOIN Products p ON oi.ProductID = p.ProductID
    """
    
    return pd.read_sql(query, engine)

# Save cleaned data back to database
def save_cleaned_data(df_clean, engine):
    """
    Save the cleaned pandas DataFrame back to SQL Server
    """
    df_clean.to_sql('Orders_Cleaned_Python', engine, if_exists='replace', index=False)
    print("✓ Cleaned data saved to Orders_Cleaned_Python table")

# Example usage (demo this part)
# engine = connect_to_database()
# if engine:
#     # Load original data
#     sql_data = load_sql_data(engine)
#     print("Original SQL data shape:", sql_data.shape)
    
#     # Save cleaned pandas data
#     save_cleaned_data(df_clean, engine)
    
#     # Compare the two approaches
#     print("Python cleaned data vs SQL original data")

# =============================================================================
# WRAP-UP DISCUSSION POINTS
# =============================================================================

print("""
=== SESSION WRAP-UP DISCUSSION ===

Key Learning Points:
1. Python pandas is powerful for data cleaning and transformation
2. Real-world data is messy - need systematic cleaning approaches  
3. Python and SQL complement each other in data pipelines
4. Data quality issues multiply when data isn't properly structured

Questions for Discussion:
- Which cleaning challenges were hardest? Why?
- How does this relate to the database design from this morning?
- When would you use Python vs SQL for data processing?
- What other data quality issues might TechMart face?

Next Session Preview:
- We'll build complete ETL pipelines
- Combine SQL and Python in automated workflows
- Handle larger datasets and streaming data
""")

# =============================================================================
# TEACHING NOTES
# =============================================================================

"""
TEACHING STRATEGY:
- Start with demo of data exploration (10 mins)
- Send them to breakout rooms with challenges (30 mins)
- Circulate between rooms - help with errors
- Bring back for show-and-tell (5 mins)  
- Demo database connection live (15 mins)

COMMON ERRORS TO EXPECT:
- Price cleaning: handling multiple formats, NaN values
- Date parsing: different formats causing failures
- Multi-product splitting: complex logic, maintaining relationships
- Database connections: connection string issues

STRETCH ACTIVITIES:
- Advanced regex for cleaning
- Data validation rules
- Performance comparison: pandas vs SQL
- Data profiling and quality metrics

LEARNING ASSESSMENT:
- Can they load and explore data?
- Do they understand common cleaning patterns?
- Can they connect the Python work to morning's SQL?
- Are they thinking about data quality systematically?
"""