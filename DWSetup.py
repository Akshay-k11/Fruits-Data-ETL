import pyodbc
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Replace with your specific SQL Server and database details
server_name = os.getenv('SERVER_HOST')
database_name = os.getenv('DB_NAME')
server_port = os.getenv('SERVER_PORT')
table_name = 'fruit_nutrition'
staging_table_name = 'fruit_nutrition_staging'
db_user = os.getenv('DB_USER')
db_password = os.getenv('DB_PASSWORD')

# Connection string using Windows Authentication.
# For other authentication methods, adjust the string accordingly.
connection_string = (
    f"DRIVER={{ODBC Driver 17 for SQL Server}};"
    f"SERVER={server_name};"
    f"DATABASE={database_name};"
    f"UID={db_user};"
    f"PWD={db_password};"
)

# SQL statement to create the table
create_table_query = f"""
CREATE TABLE {table_name} (
    id INT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    family VARCHAR(255),
    [order] VARCHAR(255),
    genus VARCHAR(255),
    calories DECIMAL(10, 2),
    fat DECIMAL(10, 2),
    sugar DECIMAL(10, 2),
    carbohydrates DECIMAL(10, 2),
    protein DECIMAL(10, 2)
);
CREATE TABLE {staging_table_name} (
    id INT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    family VARCHAR(255),
    [order] VARCHAR(255),
    genus VARCHAR(255),
    calories DECIMAL(10, 2),
    fat DECIMAL(10, 2),
    sugar DECIMAL(10, 2),
    carbohydrates DECIMAL(10, 2),
    protein DECIMAL(10, 2)
);
"""

try:
    # Establish the connection
    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()

    # Execute the CREATE TABLE query
    cursor.execute(create_table_query)
    conn.commit()

    print(f"Table '{table_name}' and '{staging_table_name}' created successfully.")

except pyodbc.Error as ex:
    sqlstate = ex.args[0]
    # Check if the error is for a table already existing
    if sqlstate == '42S01':
        print(f"Warning: Table '{table_name}' or '{staging_table_name}' already exists. Skipping creation.")
    else:
        print(f"Error creating table: {ex}")

finally:
    # Close the cursor and connection
    if 'cursor' in locals():
        cursor.close()
    if 'conn' in locals():
        conn.close()