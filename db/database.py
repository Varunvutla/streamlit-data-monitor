from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db.models import Base, DataEntry

# ✅ Direct DB config (works locally + cloud)
DATABASE_URL = "sqlite:///./data.db"

engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)

def insert_data(name, age, salary):
    session = SessionLocal()
    new_entry = DataEntry(name=name, age=age, salary=salary)
    session.add(new_entry)
    session.commit()
    session.close()

def get_all_data():
    session = SessionLocal()
    data = session.query(DataEntry).all()
    session.close()
    return data