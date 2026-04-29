import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-for-fertiliser-app'
    
    # MySQL Database configuration
    MYSQL_HOST = os.environ.get('MYSQL_HOST') or 'localhost'
    MYSQL_USER = os.environ.get('MYSQL_USER') or 'root'
    MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD') or 'Akil@mysql16'  # Replace with your actual MySQL password
    MYSQL_DB = os.environ.get('MYSQL_DB') or 'fertiliser_db'
    
    # Flask-MySQLdb requires these config variables
    # These will use the same values as above
    MYSQL_DATABASE_HOST = MYSQL_HOST
    MYSQL_DATABASE_USER = MYSQL_USER
    MYSQL_DATABASE_PASSWORD = MYSQL_PASSWORD
    MYSQL_DATABASE_DB = MYSQL_DB
    MYSQL_DATABASE_CHARSET = 'utf8mb4'
    
    # Other configurations
    ITEMS_PER_PAGE = 10 