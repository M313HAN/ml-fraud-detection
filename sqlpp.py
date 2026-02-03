# Importing libs
import pandas as pd
import argparse
import ast
import numpy as np

# Functions to perform compatibilty changes for the respective data tabel csv
def conv_date(csv_dir, change_cols, save_dir):
    # Loading csv
    df = pd.read_csv(csv_dir)

    # Iterating over cols to be refactored
    for col in change_cols:
        df[col] = pd.to_datetime(df[col], format='%m/%Y')
        df[col] = df[col].dt.strftime(f'%Y-%m-%d')

    df.to_csv(save_dir, index=False)
    return 0

def conv_bool(csv_dir, change_cols, save_dir):
    # Loading csv
    df = pd.read_csv(csv_dir)
    
    # Converting yes/no to 1/0
    for col in change_cols:
        df[col] = df[col].map({'YES': 1, 'NO': 0, 'Yes': 1, 'No': 0})
        
    df.to_csv(save_dir, index=False)
    return 0
    
def rm_currency(csv_dir, change_cols, save_dir):
    # Loading csv
    df = pd.read_csv(csv_dir)
    
    # Removing currency symbol from numerical data
    for col in change_cols:
        df[col] = df[col].str.replace('$', '', regex=False)
        
    df.to_csv(save_dir, index=False)
    return 0

def conv_nan(csv_dir, change_cols, save_dir):
    # Loading csv
    df = pd.read_csv(csv_dir)
    
    # Replacing NaN values with 0
    for col in change_cols:
        df[col] = df[col].replace(np.nan,0)
        
    df.to_csv(save_dir, index=False)
    return 0


# Main
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Preprocess CSV columns for SQL compatibility.')
    parser.add_argument('--mode', type=str, required=True, choices=['date', 'bool', 'currency', 'nan'], help='Function to run: "conv_date", "conv_bool", "rm_currency", "conv_nan"')
    parser.add_argument('--csv_path', type=str, required=True, help='Path to the input CSV file')
    parser.add_argument('--save_path', type=str, required=True, help='Path to save the output CSV')
    parser.add_argument('--change_cols', type=str, required=True, help='Comma-separated column names or a list string')
    
    args = parser.parse_args()

    # Parsing the column list
    try:
        change_cols = ast.literal_eval(args.change_cols)
        if isinstance(change_cols, str):
            change_cols = [change_cols]
    except:
        change_cols = [col.strip() for col in args.change_cols.split(',')]

    if args.mode == 'date':
        conv_date(args.csv_path, change_cols, args.save_path)
    elif args.mode == 'bool':
        conv_bool(args.csv_path, change_cols, args.save_path)
    elif args.mode == 'currency':
        rm_currency(args.csv_path, change_cols, args.save_path)
    elif args.mode == 'nan':
        conv_nan(args.csv_path, change_cols, args.save_path)