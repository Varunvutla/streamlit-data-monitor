import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from db.models import Base, DataEntry

# Load .env
load_dotenv(dotenv_path=".env")

DATABASE_URL = os.getenv("DATABASE_URL")

print("DEBUG DATABASE_URL:", DATABASE_URL)

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set. Check your .env file")

# Create engine
engine = create_engine(DATABASE_URL, echo=False)

# Session
SessionLocal = sessionmaker(bind=engine)

# Initialize DB
def init_db():
    Base.metadata.create_all(bind=engine)

# ✅ INSERT FUNCTION
def insert_data(name, age, salary):
    session = SessionLocal()
    new_entry = DataEntry(name=name, age=age, salary=salary)
    session.add(new_entry)
    session.commit()
    session.close()

# ✅ FETCH FUNCTION
def get_all_data():
    session = SessionLocal()
    data = session.query(DataEntry).all()
    session.close()
    return data