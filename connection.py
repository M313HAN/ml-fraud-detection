"""
Mysql DB connection operations
"""

import os

from sqlalchemy.engine import Engine
from sqlalchemy import create_engine
from dotenv import load_dotenv


def connect_db_engine() -> Engine:
    """
    Create a SQLAlchemy engine to connect to MySQL server DB
    
    Reads variables from .env
    """
    # Loading .env
    load_dotenv()
    
    # Extracting secret variables from .env file
    usr = os.getenv("DB_USER")
    pwd = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    db = os.getenv("DB_NAME")
    
    # Defining the url for db connection
    url = f"mysql+mysqlconnector://{usr}:{pwd}@{host}:{port}/{db}"
    
    # Defining and returning db connection engine
    return create_engine(url, future=True, echo=False)