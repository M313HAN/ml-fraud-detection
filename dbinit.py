# Importing libs
import mysql.connector
import pandas as pd
import os
from dotenv import load_dotenv 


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

##### Creating data tables #####

### cards_data ###
cursor.execute("""
CREATE TABLE IF NOT EXISTS cards (
    id INT PRIMARY KEY,
    client_id INT,
    card_brand VARCHAR(50),
    card_type VARCHAR(50),
    card_number VARCHAR(25),
    expires DATE,
    cvv VARCHAR(10),
    has_chip BOOLEAN,
    num_cards_issued INT,
    credit_limit DECIMAL(12,2),
    acct_open_date DATE,
    year_pin_last_changed YEAR,
    card_on_dark_web BOOLEAN
);
               """)

### transactions_data ###
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INT PRIMARY KEY,
    date DATETIME,
    client_id INT,
    card_id INT,
    amount DECIMAL(10,2),
    use_chip VARCHAR(50),
    merchant_id VARCHAR(50),
    merchant_city VARCHAR(100),
    merchant_state VARCHAR(50),
    zip VARCHAR(10),
    mcc VARCHAR(10),
    errors TEXT
);
               """)

### users_data ###
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY,
    current_age INT,
    retirement_age INT,
    birth_year YEAR,
    birth_month TINYINT,
    gender VARCHAR(10),
    address TEXT,
    latitude DECIMAL(9,6),
    longitude DECIMAL(9,6),
    per_capita_income DECIMAL(12,2),
    yearly_income DECIMAL(12,2),
    total_debt DECIMAL(12,2),
    credit_score INT,
    num_credit_cards INT
);
               """)

