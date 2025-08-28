# Session 3: Building a Simple ETL Pipeline (50 mins)
# Extract -> Transform -> Load: The Complete Data Engineering Workflow

import pandas as pd
import sqlalchemy as sa
from sqlalchemy import create_engine
from datetime import datetime
import logging

# =============================================================================
# SETUP: ETL Pipeline Framework (Demo - 10 mins)
# =============================================================================

# Configure logging to track our pipeline
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TechMartETL:
    """
    Simple ETL Pipeline for TechMart Data
    Combines SQL extraction with Python transformation and loading
    """
    
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.engine = None
        self.raw_data = None
        self.transformed_data = None
        
    def connect(self):
        """Establish database connection"""
        try:
            self.engine = create_engine(self.connection_string)
            logger.info("✓ Database connection established")
            return True
        except Exception as e:
            logger.error(f"✗ Database connection failed: {e}")
            return False
    
    def extract(self):
        """EXTRACT: Pull data from various sources"""
        logger.info("🔄 Starting data extraction...")
        
        # Extract from SQL database (their morning work)
        sql_query = """
        SELECT 
            c.FirstName + ' ' + c.LastName as CustomerName,
            c.Email,
            c.City,
            c.Region,
            p.ProductName,
            p.Brand,
            cat.CategoryName,
            p.Price as ProductPrice,
            oi.Quantity,
            oi.UnitPrice,
            (oi.Quantity * oi.UnitPrice) as LineTotal,
            o.OrderDate,
            o.OrderStatus
        FROM Orders o
        JOIN Customers c ON o.CustomerID = c.CustomerID
        JOIN OrderItems oi ON o.OrderID = oi.OrderID
        JOIN Products p ON oi.ProductID = p.ProductID
        JOIN Categories cat ON p.CategoryID = cat.CategoryID
        """
        
        try:
            self.raw_data = pd.read_sql(sql_query, self.engine)
            logger.info(f"✓ Extracted {len(self.raw_data)} records from database")
            
            # Also extract from the messy CSV for comparison
            messy_data = pd.read_csv('techmart_messy_data.csv')
            logger.info(f"✓ Extracted {len(messy_data)} records from CSV")
            
            return True
            
        except Exception as e:
            logger.error(f"✗ Extraction failed: {e}")
            return False
    
    def transform(self):
        """TRANSFORM: Clean and enrich the data"""
        logger.info("🔄 Starting data transformation...")
        
        if self.raw_data is None:
            logger.error("✗ No data to transform")
            return False
        
        # Create a copy for transformation
        df = self.raw_data.copy()
        
        # Transformation 1: Standardise category names
        category_mapping = {
            'Laptops': 'Laptops',
            'Smartphones': 'Smartphones', 
            'Tablets': 'Tablets',
            'Accessories': 'Accessories',
            'Gaming': 'Gaming'
        }
        df['CategoryStandard'] = df['CategoryName'].map(category_mapping).fillna(df['CategoryName'])
        
        # Transformation 2: Add calculated fields
        df['OrderMonth'] = pd.to_datetime(df['OrderDate']).dt.to_period('M')
        df['CustomerRegionCode'] = df['Region'].str[:3].str.upper()  # ENG, SCO, WAL, etc.
        
        # Transformation 3: Data quality flags
        df['HighValue'] = df['LineTotal'] > 500  # Flag high-value items
        df['RecentOrder'] = (pd.to_datetime(df['OrderDate']) >= '2024-03-01')
        
        # Transformation 4: Customer classification
        df['CustomerType'] = df.groupby('CustomerName')['LineTotal'].transform('sum').apply(
            lambda x: 'VIP' if x > 1000 else 'Regular' if x > 200 else 'New'
        )
        
        # Store transformed data
        self.transformed_data = df
        logger.info(f"✓ Transformation complete: {len(df)} records processed")
        logger.info(f"✓ Added columns: CategoryStandard, OrderMonth, CustomerRegionCode, HighValue, RecentOrder, CustomerType")
        
        return True
    
    def load(self):
        """LOAD: Save transformed data back to database"""
        logger.info("🔄 Starting data loading...")
        
        if self.transformed_data is None:
            logger.error("✗ No transformed data to load")
            return False
        
        try:
            # Load to new table
            table_name = f'Orders_ETL_Pipeline_{datetime.now().strftime("%Y%m%d_%H%M")}'
            self.transformed_data.to_sql(table_name, self.engine, if_exists='replace', index=False)
            logger.info(f"✓ Data loaded to table: {table_name}")
            
            # Create a summary table
            summary = self.create_summary()
            summary_table = f'ETL_Summary_{datetime.now().strftime("%Y%m%d_%H%M")}'
            summary.to_sql(summary_table, self.engine, if_exists='replace', index=False)
            logger.info(f"✓ Summary loaded to table: {summary_table}")
            
            return True
            
        except Exception as e:
            logger.error(f"✗ Loading failed: {e}")
            return False
    
    def create_summary(self):
        """Create business summary from transformed data"""
        df = self.transformed_data
        
        summary = pd.DataFrame({
            'Metric': [
                'Total Orders',
                'Total Revenue', 
                'Average Order Value',
                'Unique Customers',
                'VIP Customers',
                'High Value Items',
                'Top Category',
                'Top Region'
            ],
            'Value': [
                len(df),
                f"£{df['LineTotal'].sum():.2f}",
                f"£{df['LineTotal'].mean():.2f}",
                df['CustomerName'].nunique(),
                len(df[df['CustomerType'] == 'VIP']['CustomerName'].unique()),
                len(df[df['HighValue'] == True]),
                df['CategoryStandard'].value_counts().index[0],
                df['Region'].value_counts().index[0]
            ]
        })
        
        return summary
    
    def validate(self):
        """VALIDATE: Check the pipeline worked correctly"""
        logger.info("🔄 Validating pipeline results...")
        
        if self.transformed_data is None:
            logger.error("✗ No data to validate")
            return False
        
        df = self.transformed_data
        
        # Validation checks
        checks = {
            'No null customer names': df['CustomerName'].isnull().sum() == 0,
            'All prices positive': (df['LineTotal'] > 0).all(),
            'Valid order dates': df['OrderDate'].isnull().sum() == 0,
            'Customer types assigned': df['CustomerType'].isnull().sum() == 0,
            'Categories standardised': df['CategoryStandard'].isnull().sum() == 0
        }
        
        logger.info("📊 VALIDATION RESULTS:")
        for check, passed in checks.items():
            status = "✓ PASS" if passed else "✗ FAIL"
            logger.info(f"   {status}: {check}")
        
        all_passed = all(checks.values())
        logger.info(f"🎯 Overall validation: {'PASSED' if all_passed else 'FAILED'}")
        
        return all_passed
    
    def run_pipeline(self):
        """Execute the complete ETL pipeline"""
        logger.info("🚀 STARTING TECHMART ETL PIPELINE")
        logger.info("=" * 50)
        
        steps = [
            ("Connect to database", self.connect),
            ("Extract data", self.extract), 
            ("Transform data", self.transform),
            ("Load data", self.load),
            ("Validate results", self.validate)
        ]
        
        for step_name, step_function in steps:
            logger.info(f"\n📋 Step: {step_name}")
            if not step_function():
                logger.error(f"❌ PIPELINE FAILED at step: {step_name}")
                return False
        
        logger.info("\n" + "=" * 50)
        logger.info("🎉 ETL PIPELINE COMPLETED SUCCESSFULLY!")
        return True

# =============================================================================
# HANDS-ON EXERCISE (35 mins - Pairs work)
# =============================================================================

def main():
    """
    Main function for learners to run the ETL pipeline
    """
    
    # Configuration - update with your database details
    CONNECTION_STRING = "mssql+pyodbc://your_server/TechMart?driver=ODBC+Driver+17+for+SQL+Server"
    
    print("🏪 TechMart ETL Pipeline")
    print("Combining SQL and Python for complete data processing")
    print()
    
    # Create and run the pipeline
    etl = TechMartETL(CONNECTION_STRING)
    
    # Run the complete pipeline
    success = etl.run_pipeline()
    
    if success:
        print("\n📈 BUSINESS INSIGHTS:")
        print("Run these SQL queries on your new ETL table to see the results!")
        
        # Provide SQL queries they can run to validate
        queries = [
            "-- Find VIP customers",
            "SELECT DISTINCT CustomerName, CustomerType FROM [your_etl_table] WHERE CustomerType = 'VIP';",
            "",
            "-- Revenue by category", 
            "SELECT CategoryStandard, SUM(LineTotal) as Revenue FROM [your_etl_table] GROUP BY CategoryStandard;",
            "",
            "-- High-value items",
            "SELECT CustomerName, ProductName, LineTotal FROM [your_etl_table] WHERE HighValue = 1;",
            "",
            "-- Monthly trends",
            "SELECT OrderMonth, COUNT(*) as Orders, SUM(LineTotal) as Revenue FROM [your_etl_table] GROUP BY OrderMonth;"
        ]
        
        for query in queries:
            print(query)
    
    else:
        print("\n❌ Pipeline failed - check the logs above for details")

# =============================================================================
# TEACHING EXERCISES FOR PAIRS (Breakout rooms)
# =============================================================================

# EXERCISE 1: Modify the transformation (10 mins)
def exercise_1():
    """
    Add your own transformation to the pipeline
    Ideas:
    - Add a season classifier based on order date
    - Flag customers with multiple orders 
    - Calculate days since last order
    - Add product popularity ranking
    """
    pass

# EXERCISE 2: Add data quality checks (10 mins) 
def exercise_2():
    """
    Enhance the validation function
    Ideas:
    - Check for duplicate orders
    - Validate email formats
    - Flag unusually high/low prices
    - Check for missing product information
    """
    pass

# EXERCISE 3: Create business reports (10 mins)
def exercise_3():
    """
    Enhance the summary function
    Ideas:
    - Top 5 customers by revenue
    - Product performance metrics
    - Regional sales analysis
    - Customer retention insights
    """
    pass

# =============================================================================
# TEACHING NOTES AND WRAP-UP
# =============================================================================

"""
TEACHING APPROACH (50 minutes):

1. DEMO PHASE (10 mins):
   - Walk through the ETL class structure
   - Explain Extract, Transform, Load concepts
   - Show logging and validation importance
   - Run one example pipeline live

2. BUILD PHASE (35 mins):
   - Pairs work in breakout rooms
   - They run the basic pipeline first 
   - Then choose one exercise to extend it
   - Teacher circulates between rooms

3. WRAP-UP (5 mins):
   - Reconvene and share results
   - Connect to upcoming modules
   - Celebrate successful pipelines!

COMMON ISSUES TO EXPECT:
- Database connection strings
- File paths for CSV files  
- SQL permission errors
- Python package imports

SUCCESS METRICS:
- Pipeline runs without errors
- Data appears in new database table
- Validation checks pass
- Students can explain ETL concept

CONNECTION TO UPCOMING MODULES:
- Module 4 (Planning): "You'll learn to design these properly"
- Module 5 (Development): "You'll build complex, production-ready pipelines"  
- Module 6 (Operations): "You'll monitor and manage pipeline health"

KEY TAKEAWAYS:
✓ ETL combines SQL and Python skills
✓ Data engineering is about reliable, repeatable processes
✓ Validation and logging are essential
✓ This workflow scales from small to massive datasets
"""

if __name__ == "__main__":
    main()