from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker 
import time
import psycopg2
from psycopg2.extras import RealDictCursor
from .config import Settings
settings = Settings()
SQLALCHEMY_DATABASE_URL = f'postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}' #expose the database url issued in .env file in production

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit = False, autoflush=False, bind=engine)
Base = declarative_base()

#dependecy
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Connect to the database for raw SQL queries with psycopg2
while True:
    try:
        conn = psycopg2.connect(host='localhost', dbname='fastapi', 
                            user='postgres', password= 'mbb00luqman',
                            cursor_factory=RealDictCursor)
        cursor = conn.cursor()
        print("Database connection was successful!")
        break

    except Exception as error:
        print("Connecting to database failed")
        print("Error: ", error)
        time.sleep(2)