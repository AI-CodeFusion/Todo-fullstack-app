import asyncio
import asyncpg
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get database URL from environment
database_url = os.getenv('DATABASE_URL', '').replace('postgresql+asyncpg', 'postgresql')

async def test_db_operations():
    print("Testing database operations...")
    
    # Connect to the database
    conn = await asyncpg.connect(dsn=database_url)
    
    try:
        # Insert a test user
        user_id = await conn.fetchval("""
            INSERT INTO "user"(email, hashed_password, created_at, updated_at, is_active)
            VALUES($1, $2, NOW(), NOW(), $3)
            RETURNING id
        """, "test@example.com", "hashed_test_password", True)

        print(f"Created user with ID: {user_id}")

        # Insert a test task for the user
        task_id = await conn.fetchval("""
            INSERT INTO task(title, description, is_completed, due_date, user_id, created_at, updated_at)
            VALUES($1, $2, $3, $4, $5, NOW(), NOW())
            RETURNING id
        """, "Test Task", "This is a test task", False, None, user_id)

        print(f"Created task with ID: {task_id}")

        # Retrieve the user
        user = await conn.fetchrow('SELECT * FROM "user" WHERE id = $1', user_id)
        print(f"Retrieved user: {user['email']}")

        # Retrieve tasks for the user
        tasks = await conn.fetch('SELECT * FROM task WHERE user_id = $1', user_id)
        print(f"Found {len(tasks)} task(s) for the user")

        for task in tasks:
            print(f"  - Task: {task['title']}, Completed: {task['is_completed']}")

        # Clean up test data
        await conn.execute('DELETE FROM task WHERE id = $1', task_id)
        await conn.execute('DELETE FROM "user" WHERE id = $1', user_id)
        print("Cleaned up test data")
        
    finally:
        await conn.close()
    
    print("Database operations test completed successfully!")

if __name__ == "__main__":
    asyncio.run(test_db_operations())