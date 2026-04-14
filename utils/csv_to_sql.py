import pandas as pd
import sqlite3
import os 
db_name = 'customer_support_database.db'

def initialize_database(csv_path:str, db_name:str, table_name:str):
    """
    Checks if a database exists. If not, creates it with help of csv file
    """
    # 1. Check if the database file already exists
    if os.path.exists(db_name):
        print(f"Database '{db_name}' already exists. Skipping initialization.")
        return False

    # 2. Check if the source CSV exists
    if not os.path.exists(csv_path):
        print(f"Error: Source file '{csv_path}' not found.")
        return False

    try:
        print(f"Initializing new database: {db_name}...")
        df = pd.read_csv(csv_path)

        with sqlite3.connect(db_name) as conn:
            df.to_sql(table_name, conn, if_exists='replace', index=False)
        
        print(f"Success: Table '{table_name}' created in '{db_name}'.")
        return True

    except Exception as e:
        print(f"An error occurred during setup: {e}")
        return False



# if not os.path.exists(db_name):
#     print(f"Creating new database: {db_name}")
    
#     # Load CSV data
#     df = pd.read_csv('customer_support_tickets.csv')

#     # Connect and write data
#     conn = sqlite3.connect(db_name)
#     df.to_sql('my_table', conn, if_exists='replace', index=False)
    
#     conn.close()
#     print("Database and table created successfully.")
# else:
#     print(f"Database '{db_name}' already exists. Skipping creation.")