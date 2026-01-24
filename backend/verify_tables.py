import asyncio
import asyncpg
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get database URL from environment
database_url = os.getenv('DATABASE_URL', '').replace('postgresql+asyncpg', 'postgresql')

async def check_tables():
    # Connect to the database
    conn = await asyncpg.connect(dsn=database_url)
    
    try:
        # Query to check if tables exist
        tables_query = """
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        AND table_type = 'BASE TABLE';
        """
        
        rows = await conn.fetch(tables_query)
        table_names = [row['table_name'] for row in rows]
        
        print("Tables in the database:")
        for table_name in table_names:
            print(f"- {table_name}")
        
        # Check for our specific tables
        expected_tables = {'user', 'task'}
        existing_tables = set(table_names)
        
        missing_tables = expected_tables - existing_tables
        if missing_tables:
            print(f"\nMissing tables: {missing_tables}")
        else:
            print(f"\nAll expected tables ({expected_tables}) are present!")
            
        # If tables exist, check their structure
        for table in expected_tables:
            if table in table_names:
                print(f"\nStructure of '{table}' table:")
                columns_query = f"""
                SELECT column_name, data_type, is_nullable
                FROM information_schema.columns
                WHERE table_name = '{table}'
                ORDER BY ordinal_position;
                """
                
                columns = await conn.fetch(columns_query)
                for col in columns:
                    print(f"  - {col['column_name']}: {col['data_type']} ({'nullable' if col['is_nullable'] == 'YES' else 'not nullable'})")
    
    finally:
        await conn.close()

if __name__ == "__main__":
    asyncio.run(check_tables())