# Session 4: Simple ETL Pipeline - Beginner Friendly (50 mins)
# A gentle introduction to Extract, Transform, Load

import pandas as pd

# =============================================================================
# STEP 1: EXTRACT - Get the data (10 mins demo)
# =============================================================================

print("🔍 STEP 1: EXTRACT - Getting our data")
print("=" * 40)

# Extract from CSV file (simpler than database for beginners)
print("Loading TechMart data from CSV file...")
df = pd.read_csv('techmart_messy_data.csv')

print(f"✓ Loaded {len(df)} rows of data")
print(f"✓ Columns: {list(df.columns)}")
print("\nFirst 3 rows:")
print(df.head(3))

# =============================================================================
# STEP 2: TRANSFORM - Clean the data (25 mins - pairs work)
# =============================================================================

print("\n🔧 STEP 2: TRANSFORM - Cleaning our data")
print("=" * 40)

# Start with a copy of our data
df_clean = df.copy()

# TRANSFORMATION 1: Fix missing phone numbers (Easy)
print("\n--- Fix missing phone numbers ---")
missing_phones = df_clean['Phone'].isnull().sum()
print(f"Rows with missing phone numbers: {missing_phones}")

# Fill missing phones with a placeholder
df_clean['Phone'] = df_clean['Phone'].fillna('Not provided')
print("✓ Fixed missing phone numbers")

# TRANSFORMATION 2: Standardise categories (Medium)
print("\n--- Standardise categories ---")
print("Current categories:", df_clean['Category'].unique())

# Simple replacements - no complex mapping needed
df_clean['Category'] = df_clean['Category'].str.lower()  # Make all lowercase
df_clean['Category'] = df_clean['Category'].str.replace('laptop', 'laptops')  # Standardise laptops
df_clean['Category'] = df_clean['Category'].str.replace('phone', 'smartphones')  # Standardise phones

print("Cleaned categories:", df_clean['Category'].unique())
print("✓ Standardised category names")

# TRANSFORMATION 3: Clean price data (Medium)
print("\n--- Clean price data ---")
print("Sample prices before cleaning:")
print(df_clean['Price'].head(3).tolist())

def simple_price_clean(price_text):
    """Simple price cleaning - just remove £ symbol and convert to number"""
    if pd.isna(price_text):
        return 0
    
    # Convert to string and remove £ symbol
    clean_price = str(price_text).replace('£', '')
    
    # For complex prices like "£649.99 + £89.99", just take the first number
    if '+' in clean_price:
        clean_price = clean_price.split('+')[0].strip()
    
    # Try to convert to number
    try:
        return float(clean_price)
    except:
        return 0

# Apply our price cleaning function
df_clean['Price_Clean'] = df_clean['Price'].apply(simple_price_clean)

print("Sample prices after cleaning:")
print(df_clean['Price_Clean'].head(3).tolist())
print("✓ Cleaned price data")

# TRANSFORMATION 4: Add useful information (Easy)
print("\n--- Add useful columns ---")

# Add order month
df_clean['Order_Month'] = 'March 2024'  # Simple - all orders are from March

# Flag expensive items
df_clean['Expensive_Item'] = df_clean['Price_Clean'] > 500

# Count expensive items
expensive_count = df_clean['Expensive_Item'].sum()
print(f"✓ Found {expensive_count} expensive items (over £500)")

# =============================================================================
# STEP 3: LOAD - Save the cleaned data (10 mins demo)
# =============================================================================

print("\n💾 STEP 3: LOAD - Saving our cleaned data")
print("=" * 40)

# Save to a new CSV file
output_filename = 'techmart_cleaned_data.csv'
df_clean.to_csv(output_filename, index=False)
print(f"✓ Saved cleaned data to {output_filename}")

# Show what we accomplished
print(f"\n📊 PIPELINE SUMMARY:")
print(f"   • Started with: {len(df)} rows")
print(f"   • Ended with: {len(df_clean)} rows")
print(f"   • Fixed: {missing_phones} missing phone numbers") 
print(f"   • Standardised: categories and prices")
print(f"   • Added: order month and expensive item flags")

# =============================================================================
# STEP 4: VALIDATE - Check our work (5 mins)
# =============================================================================

print("\n✅ STEP 4: VALIDATE - Checking our work")
print("=" * 40)

# Simple validation checks
checks = []

# Check 1: No missing phone numbers
no_missing_phones = df_clean['Phone'].isnull().sum() == 0
checks.append(("No missing phones", no_missing_phones))

# Check 2: All prices are numbers
all_prices_numeric = df_clean['Price_Clean'].dtype in ['int64', 'float64']
checks.append(("All prices are numbers", all_prices_numeric))

# Check 3: Categories are standardised
categories_clean = len(df_clean['Category'].unique()) <= 6  # Should have fewer unique values now
checks.append(("Categories standardised", categories_clean))

# Print validation results
print("Validation Results:")
for check_name, passed in checks:
    status = "✓ PASS" if passed else "✗ FAIL"
    print(f"   {status}: {check_name}")

all_passed = all([check[1] for check in checks])
print(f"\n🎯 Overall Result: {'SUCCESS!' if all_passed else 'Some issues found'}")

# =============================================================================
# HANDS-ON EXERCISES FOR PAIRS (Choose 1)
# =============================================================================

print("\n🚀 YOUR TURN - Choose one exercise to try:")
print("=" * 40)

def exercise_a_customer_analysis():
    """EXERCISE A: Customer Analysis (Easier)"""
    print("\n📝 EXERCISE A: Customer Analysis")
    print("Try these tasks:")
    print("1. Count how many unique customers we have")
    print("2. Find customers who appear more than once")
    print("3. Create a 'Frequent_Customer' flag")
    
    # Starter code:
    unique_customers = df_clean['Customer Name'].nunique()
    print(f"Hint: We have {unique_customers} unique customers")
    
    # TODO: Find customers with multiple orders
    # customer_counts = df_clean['Customer Name'].value_counts()
    # frequent_customers = customer_counts[customer_counts > 1]

def exercise_b_product_insights():
    """EXERCISE B: Product Insights (Medium)"""
    print("\n📝 EXERCISE B: Product Insights") 
    print("Try these tasks:")
    print("1. Find the most expensive product")
    print("2. Count products by category")
    print("3. Calculate average price by category")
    
    # Starter code:
    most_expensive = df_clean.loc[df_clean['Price_Clean'].idxmax()]
    print(f"Hint: Most expensive item costs £{most_expensive['Price_Clean']}")
    
    # TODO: Group by category and calculate averages
    # category_stats = df_clean.groupby('Category')['Price_Clean'].agg(['count', 'mean'])

def exercise_c_sales_summary():
    """EXERCISE C: Sales Summary (Harder)"""
    print("\n📝 EXERCISE C: Sales Summary")
    print("Try these tasks:")
    print("1. Calculate total sales value")
    print("2. Find the best-selling category")
    print("3. Create a simple sales report")
    
    # Starter code:
    total_sales = df_clean['Price_Clean'].sum()
    print(f"Hint: Total sales value is £{total_sales:.2f}")
    
    # TODO: Create a summary report
    # sales_by_category = df_clean.groupby('Category')['Price_Clean'].sum().sort_values(ascending=False)

# =============================================================================
# WHAT HAPPENS NEXT? (Wrap-up discussion)
# =============================================================================

print("""
🔮 WHAT'S NEXT IN YOUR DATA ENGINEERING JOURNEY?

Today you learned:
✓ SQL for structured data storage and querying
✓ Python for data cleaning and transformation  
✓ ETL pipelines that combine both skills

In the upcoming modules you'll learn:

📋 Module 4 (Planning): How to design data products properly
   • Requirements gathering and stakeholder management
   • Agile methods for data projects
   • Testing and quality planning

🛠️ Module 5 (Development): Building production-ready systems
   • Advanced Python for data processing
   • Automated pipelines and workflows
   • Version control and collaboration

⚡ Module 6 (Operations): Running systems in production
   • Monitoring and troubleshooting
   • Performance optimisation
   • Incident management

🎯 Key Takeaway: Today's simple pipeline scales up to handle millions of records!
""")

# =============================================================================
# TEACHING NOTES
# =============================================================================

"""
SIMPLIFIED APPROACH CHANGES:
✓ Uses CSV files instead of database connections
✓ Simple functions with clear explanations
✓ Step-by-step progression
✓ Choose-your-own difficulty exercises
✓ Lots of print statements to show progress

TEACHING STRATEGY:
1. Demo steps 1-4 live (25 mins total)
2. Pairs choose and work on one exercise (20 mins) 
3. Quick show-and-tell (5 mins)

BEGINNER-FRIENDLY FEATURES:
• No complex error handling
• Clear variable names
• Lots of comments and print statements
• Simple pandas operations only
• Optional exercises by difficulty

ASSESSMENT:
• Can they follow the ETL concept?
• Do they understand data transformation?
• Are they comfortable with basic pandas?
• Can they see the bigger picture?
"""