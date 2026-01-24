import os
import subprocess
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set the ONLINE_MIGRATION environment variable
os.environ['ONLINE_MIGRATION'] = 'true'

# Run the alembic command with the environment properly set
result = subprocess.run([
    'python', '-m', 'alembic', 'upgrade', 'head'
], cwd='.', capture_output=True, text=True, env=os.environ)

print("Return code:", result.returncode)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)

if result.returncode == 0:
    print("\nMigration completed successfully!")
else:
    print("\nError running migration.")