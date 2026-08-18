from sqlalchemy import create_engine, ForeignKey, Date, Enum as SQLEnum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy import Column, Integer, String, DECIMAL, TIMESTAMP  
from enum import Enum

# Database configuration
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://webapp:nKWUyBqOzd/1ukH4@localhost/webapp"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Enum for Role information
class InfoRole(str, Enum):
    admin = "admin"
    user = "user"

class AnimalStatus(str, Enum):
    Available = "Available"
    Reserved = "Reserved"
    Sold = "Sold"

class OrderStatus(str, Enum):
    Processing = "Processing"
    Completed = "Completed"

class OrderType(str, Enum):
    Animal = "Animal"
    Product = "Product"

# SQLAlchemy Models
class UserDB(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(24), nullable = False)
    surname = Column(String(24), nullable = False)
    address = Column(String(255), nullable = False)
    email = Column(String(255), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(SQLEnum(InfoRole), nullable=False, default=InfoRole.user)

class ProductsDB(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(24), nullable = False)
    price = Column(DECIMAL(10,2), nullable = False)
    quantity = Column(Integer, nullable = False)
    description = Column(String(255), nullable = False)
    origin = Column(String(24), nullable = False)
    type = Column(String(24), nullable = False)

class AnimalsDB(Base):
    __tablename__ = "animals"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(24), nullable = False)
    description = Column(String(255), nullable = False)
    age = Column(Integer, nullable = False)
    price = Column(DECIMAL(10,2), nullable = False)
    status = Column(SQLEnum(AnimalStatus), nullable = False, default = AnimalStatus.Available)
    type = Column(String(24), nullable = False)
    breed = Column(String(24), nullable = False)

class OrdersDB(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    status = Column(SQLEnum(OrderStatus), nullable = False, default = OrderStatus.Processing)
    price = Column(DECIMAL(10,2), nullable = False)
    quantity = Column(Integer, nullable = False)
    type = Column(SQLEnum(OrderType), nullable = False)
    orderDate = Column(TIMESTAMP, nullable = False)
    deliveryDate = Column(TIMESTAMP, nullable = True)
    userID = Column(Integer, ForeignKey("users.id"), nullable = False)
    animalID = Column(Integer, ForeignKey("animals.id"), nullable = True)
    productID = Column(Integer, ForeignKey("products.id"), nullable = True)



# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()