# Importing libs
import mysql.connector
import pandas as pd
import sys
import argparse
import os
from dotenv import load_dotenv

# Function to load a single csv file to its matching table
def csv2sql(csv_path, table_name, cursor, connection, chunk_size=1000):
    # Reading csv
    df = pd.read_csv(csv_path)

    # Gathing column heads
    colnames = ', '.join(df.columns)
    ph = ', '.join(['%s'] * len(df.columns))    # Placeholders
    
    # Insert query using aliasing
    insert = f"INSERT INTO {table_name} ({colnames}) VALUES ({ph})"

    # Converting df into tuple list
    data = [tuple(row) for row in df.to_numpy()]
    
    # Iterating over all chunks and inserting to SQL db
    for i in range(0, total_rows:=len(data), chunk_size):
        chunk = data[i:i+chunk_size]
        cursor.executemany(insert, chunk)
        connection.commit()

        # Progress bar implementation for chuck insertion to SQL db
        progress = ((i + chunk_size) / total_rows) * 100
        if progress > 100:
            progress = 100
        bar_len = 30
        filled_len = int(bar_len * progress // 100)
        bar = '=' * filled_len + '-' * (bar_len - filled_len)
        print(f'\r[{bar}] {progress:.2f}% ({min(i + chunk_size, total_rows)}/{total_rows}) rows inserted into {table_name}', end='')

    print(f'\nLoaded \x1b[31m{total_rows}\x1b[0m rows into \x1b[31m{table_name}\x1b[0m')
        

if __name__ == '__main__':
    
    parser = argparse.ArgumentParser(description='Upload CSV files to MySQL tables.')
    parser.add_argument('--csv_paths', type=str, required=True, help='Comma-separated list of CSV file paths')
    parser.add_argument('--table_names', type=str, required=True, help='Comma-separated list of corresponding table names')

    args = parser.parse_args()

    csv_paths = args.csv_paths.split(',')
    table_names = args.table_names.split(',')

    if len(csv_paths) != len(table_names):
        print('Error: Number of CSV paths must match number of table names.')
        sys.exit(1)
    
    # Loading .env
    load_dotenv()
    
    # Extracting secret variables from .env file
    usr = os.getenv("DB_USER")
    pwd = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    db = os.getenv("DB_NAME")

    # Connecting to mySQL server
    connection = mysql.connector.connect(
        host=host,
        user=usr,
        password=pwd
    )

    # Init cursor obj
    cursor = connection.cursor()
    
    # Creating db if it does not already exist
    cursor.execute('CREATE DATABASE IF NOT EXISTS Project_FraudDetection;')

    # Switching to project db
    cursor.execute("USE Project_FraudDetection;")
    
    # Calling csv2sql for each csv/table pair
    for path, table in zip(csv_paths, table_names):
        csv2sql(path, table, cursor, connection)
    
    # Close resources
    cursor.close()
    connection.close()