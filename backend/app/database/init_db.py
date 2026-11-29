from app.database.base import Base
from app.database.session import engine
from app.models import Incident
from app.models.users import User


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()
