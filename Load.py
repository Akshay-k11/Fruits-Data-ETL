from sqlalchemy import create_engine
import pandas as pd
import os
from dotenv import load_dotenv
from Transform import to_df
from APIExtraction import get_data


#Load data from API 
url = "https://www.fruityvice.com/api/fruit/all"
data = get_data(url)
df = to_df(data)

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
    df.to_sql('fruit_nutrition_staging', engine, if_exists='replace', index=False)
    # Establish a connection
    with engine.connect() as connection:
        print("Successfully connected to SQL Server!")

        # Example: Execute a query and fetch data using pandas
        query = """
                MERGE INTO fruit_nutrition AS T
                USING fruit_nutrition_staging AS S
                ON T.name = S.name
                WHEN MATCHED THEN
                    UPDATE SET
                        T.family = S.family,
                        T.order = S.order,
                        T.genus = S.genus,
                        T.calories = S.calories,
                        T.fat = S.fat,
                        T.sugar = S.sugar,
                        T.carbohydrates = S.carbohydrates,
                        T.protein = S.protein
                WHEN NOT MATCHED BY TARGET THEN
                    INSERT (name, family, order, genus, calories, fat, sugar, carbohydrates, protein)
                    VALUES (S.name, S.family, S.order, S.genus, S.calories, S.fat, S.sugar, S.carbohydrates, S.protein);
                """
  # Replace YourTableName
        df = pd.read_sql_query(query, connection)
        print("\nFetched Data:")
        print(df)

except Exception as e:
    print(f"Error connecting to SQL Server: {e}")
