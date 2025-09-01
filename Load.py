from sqlalchemy import create_engine
import pandas as pd
import os
from dotenv import load_dotenv

# Define connection parameters
server_name = os.getenv('SERVER_HOST')
database_name = os.getenv('DB_NAME')
driver_name = "ODBC Driver 17 for SQL Server"  # Verify this name on your system
db_user = os.getenv('DB_USER')
db_password = os.getenv('DB_PASSWORD')

# Construct the connection string
# For SQL Server Authentication:
# connection_string = f"mssql+pyodbc://{username}:{password}@{server_name}/{database_name}?driver={driver_name}"


connection_string = (
    f"mssql+pyodbc://{db_user}:{db_password}@{server_name}/{database_name}?"
    f"driver={driver_name}"
)

try:
    # Create the engine
    engine = create_engine(connection_string)

    # Establish a connection
    with engine.connect() as connection:
        print("Successfully connected to SQL Server!")

        # Example: Execute a query and fetch data using pandas
        query = "SELECT TOP 5 * FROM YourTableName"  # Replace YourTableName
        df = pd.read_sql_query(query, connection)
        print("\nFetched Data:")
        print(df)

except Exception as e:
    print(f"Error connecting to SQL Server: {e}")
