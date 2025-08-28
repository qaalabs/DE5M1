# Session 2: Python for Data Processing - TechMart Data Cleaning
# Jupyter Notebook Format

# Cell 1: [Markdown]
"""
# Session 2: Python for Data Processing 🐍

**Learning Objectives:**
- Load and explore messy data with pandas
- Apply common data cleaning techniques
- Connect Python to SQL databases
- Understand how Python complements SQL in data pipelines

**Duration:** 70 minutes
- 15 mins: Overview and exploration
- 40 mins: Hands-on cleaning challenges
- 15 mins: Database connections

Let's clean up TechMart's messy data!
"""

# Cell 2: [Code] - Setup and Imports
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("📦 Libraries loaded successfully!")
print("Python version:", pd.__version__)

# Cell 3: [Markdown]
"""
## 🔍 Part 1: Load and Explore the Data (15 minutes)

First, let's see what we're working with. TechMart's data is... interesting! 😅
"""

# Cell 4: [Code] - Load the messy data
# Load TechMart's messy CSV data
df = pd.read_csv('techmart_messy_data.csv')

print("=== INITIAL DATA EXPLORATION ===")
print(f"📊 Shape: {df.shape[0]} rows, {df.shape[1]} columns")
print(f"\n📋 Columns: {df.columns.tolist()}")

# Cell 5: [Code] - First look at the data
# Take a peek at what we're dealing with
print("👀 First 5 rows:")
df.head()

# Cell 6: [Code] - Data types and missing values
print("🔍 Data Types:")
print(df.dtypes)
print(f"\n❓ Missing Values:")
print(df.isnull().sum())

# Cell 7: [Markdown]
"""
### 🤔 What problems do you see?

Look at the data above and discuss with your pair:
1. What data quality issues can you spot?
2. Which columns need cleaning?
3. How would these problems affect business analysis?

**Write your observations here:**
"""

# Cell 8: [Code] - Explore categories
print("📂 Unique categories:")
print(df['Category'].value_counts())
print(f"\n📧 Email formats:")
print(df['Email'].head(10))

# Cell 9: [Markdown]
"""
## 🧹 Part 2: Data Cleaning Challenges (40 minutes)

Work in pairs to tackle these challenges. Start with Challenge 1 and work your way through.
Each challenge builds your pandas skills step by step!
"""

# Cell 10: [Markdown]
"""
### 🎯 Challenge 1: Fix Inconsistent Categories (8 minutes)

**Problem:** Categories are inconsistent - "laptop", "Laptop", "phone", "smartphone"

**Your Task:** Standardise all category names

**Hint:** Use `.str.lower()` and create a mapping dictionary
"""

# Cell 11: [Code] - Challenge 1 - Students fill this in
# TODO: Create a mapping dictionary to standardise categories
# Example: {'laptop': 'Laptops', 'phone': 'Smartphones', ...}

category_mapping = {
    # YOUR CODE HERE
}

# TODO: Apply the mapping to create a new 'Category_Clean' column
# Hint: df['Category_Clean'] = df['Category'].str.lower().map(category_mapping)

# Test your solution
print("Original categories:", df['Category'].unique())
# print("Cleaned categories:", df['Category_Clean'].unique())

# Cell 12: [Markdown]
"""
### 💰 Challenge 2: Clean Price Data (8 minutes)

**Problem:** Prices have different formats: "£1299.99", "749.99", "£649.99 + £89.99"

**Your Task:** Extract clean numeric prices

**Hint:** Remove £ symbols, handle additions, convert to float
"""

# Cell 13: [Code] - Challenge 2 - Students fill this in
def clean_price(price_str):
    """
    Clean price strings to extract numeric values
    Handle formats like: "£1299.99", "749.99", "£649.99 + £89.99"
    """
    if pd.isna(price_str):
        return None
    
    # TODO: Your code here
    # Steps:
    # 1. Convert to string and remove £ symbols
    # 2. Handle "+" for multiple prices (maybe take the first one?)
    # 3. Convert to float
    # 4. Handle any errors
    
    return float(price_str)  # Replace this line

# Test with a few examples
test_prices = ["£1299.99", "749.99", "£649.99 + £89.99"]
for price in test_prices:
    # cleaned = clean_price(price)
    # print(f"{price} -> {cleaned}")
    pass

# Apply to the dataframe
# df['Price_Clean'] = df['Price'].apply(clean_price)

# Cell 14: [Markdown]
"""
### 📅 Challenge 3: Standardise Date Formats (8 minutes)

**Problem:** Dates in different formats: "01/03/2024", "2/3/24", "March 2024"

**Your Task:** Convert all dates to standard datetime format

**Hint:** Use `pd.to_datetime()` with `errors='coerce'`
"""

# Cell 15: [Code] - Challenge 3 - Students fill this in
def clean_date(date_str):
    """
    Convert various date formats to standard datetime
    """
    if pd.isna(date_str):
        return None
    
    # TODO: Your code here
    # Handle special cases like "March 2024"
    # Use pd.to_datetime() for standard formats
    
    return pd.to_datetime(date_str, errors='coerce')

# Test your function
test_dates = ["01/03/2024", "2/3/24", "March 2024"]
for date in test_dates:
    # cleaned = clean_date(date)
    # print(f"{date} -> {cleaned}")
    pass

# Apply to dataframe
# df['Order_Date_Clean'] = df['Order Date'].apply(clean_date)

# Cell 16: [Markdown]
"""
### 👥 Challenge 4: Identify Duplicate Customers (8 minutes)

**Problem:** Same customers with different email formats or contact details

**Your Task:** Find and flag potential duplicate customers

**Hint:** Group by customer name and check for variations
"""

# Cell 17: [Code] - Challenge 4 - Students fill this in
# Find customers who appear multiple times
name_counts = df['Customer Name'].value_counts()
duplicates = name_counts[name_counts > 1]

print("🔍 Customers appearing multiple times:")
print(duplicates)

# Look at the duplicate records in detail
for name in duplicates.index[:3]:  # Show first 3
    print(f"\n--- {name} ---")
    customer_records = df[df['Customer Name'] == name][['Customer Name', 'Email', 'Phone']]
    print(customer_records)

# TODO: Create a function to flag duplicates
def flag_duplicates(df):
    """Flag rows that might be duplicate customers"""
    # Your code here
    # Ideas: Check for same name with different emails/phones
    return df

# Cell 18: [Markdown]
"""
### 🔧 Challenge 5: Add Useful Columns (8 minutes)

**Problem:** Missing business-useful information

**Your Task:** Add columns that would help TechMart's business analysis

**Ideas:**
- High value item flag (>£500)
- Customer type (based on total spending)
- Order month
- Price category (budget/mid-range/premium)
"""

# Cell 19: [Code] - Challenge 5 - Students fill this in
# TODO: Add useful business columns

# Example: Flag expensive items
# df['High_Value'] = df['Price_Clean'] > 500

# TODO: Add more useful columns
# Ideas:
# - df['Order_Month'] = df['Order_Date_Clean'].dt.month
# - df['Customer_Type'] = based on total spending
# - df['Price_Category'] = budget/mid/premium based on price ranges

print("✅ Added business intelligence columns!")

# Cell 20: [Markdown]
"""
## 📊 Part 3: Database Connections (15 minutes)

Now let's connect our cleaned Python data back to the database we created this morning!
"""

# Cell 21: [Code] - Database connection setup
# Note: This requires sqlalchemy and pyodbc
try:
    import sqlalchemy as sa
    from sqlalchemy import create_engine
    print("✅ Database libraries imported")
except ImportError:
    print("❌ Need to install: pip install sqlalchemy pyodbc")

# Database connection (update with your details)
connection_string = "mssql+pyodbc://your_server/TechMart?driver=ODBC+Driver+17+for+SQL+Server"

def connect_to_database():
    """Connect to TechMart database"""
    try:
        engine = create_engine(connection_string)
        print("✅ Connected to TechMart database")
        return engine
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return None

# Cell 22: [Code] - Load original SQL data for comparison
def compare_with_sql_data():
    """Compare our Python cleaning with original SQL data"""
    engine = connect_to_database()
    
    if engine:
        # Load data from this morning's database
        sql_query = """
        SELECT c.FirstName + ' ' + c.LastName as CustomerName,
               p.ProductName, p.Price, o.OrderDate
        FROM Orders o
        JOIN Customers c ON o.CustomerID = c.CustomerID  
        JOIN OrderItems oi ON o.OrderID = oi.OrderID
        JOIN Products p ON oi.ProductID = p.ProductID
        """
        
        sql_data = pd.read_sql(sql_query, engine)
        print(f"📊 SQL data shape: {sql_data.shape}")
        print(f"📊 Python cleaned data shape: {df.shape}")
        
        return sql_data
    
    return None

# Run the comparison
# sql_data = compare_with_sql_data()

# Cell 23: [Code] - Save cleaned data back to database
def save_to_database(df_clean):
    """Save our cleaned pandas data to SQL Server"""
    engine = connect_to_database()
    
    if engine:
        try:
            # Save to a new table
            df_clean.to_sql('Python_Cleaned_Data', engine, 
                          if_exists='replace', index=False)
            print("✅ Cleaned data saved to Python_Cleaned_Data table")
        except Exception as e:
            print(f"❌ Save failed: {e}")

# Save your cleaned data
# save_to_database(df)

# Cell 24: [Markdown]
"""
## 🎯 Wrap-up and Reflection

### What did you learn today?

**SQL Skills (Morning):**
- Database design and normalisation
- SQL queries and joins
- Structured data storage

**Python Skills (Afternoon):**
- Data exploration with pandas
- Cleaning messy real-world data
- Connecting Python to databases

### Discussion Questions:
1. When would you use SQL vs Python for data processing?
2. What was the trickiest part of cleaning the TechMart data?
3. How does this relate to what you'll learn in the upcoming modules?

### Next Steps:
- **Module 4 (Planning):** Design data products properly
- **Module 5 (Development):** Build production systems  
- **Module 6 (Operations):** Monitor and maintain pipelines
"""

# Cell 25: [Code] - Final summary
print("🎉 SESSION 2 COMPLETE!")
print("=" * 40)
print("✅ Loaded and explored messy data")
print("✅ Applied data cleaning techniques") 
print("✅ Connected Python to SQL database")
print("✅ Ready for tomorrow's ETL pipeline session!")

# Cell 26: [Markdown]
"""
## 🏠 Homework (Optional)

If you want to practice more:

1. **Load your workplace data** into pandas and explore it
2. **Try the cleaning techniques** on your own datasets
3. **Think about data quality** - what issues does your organisation face?
4. **Read about ETL pipelines** - we'll build one in Session 3!

Great work today! 👏
"""