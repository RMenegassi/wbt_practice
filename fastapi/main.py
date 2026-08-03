from typing import List
from datetime import date, datetime
from fastapi import FastAPI, HTTPException, Depends
from passlib.context import CryptContext
from typing import Optional
from pydantic import BaseModel, EmailStr
from datetime import date
from sqlalchemy.orm import Session
from database import *



# Pydantic Models
class UserBase(BaseModel):
    email: EmailStr
    role: str = "user"
    name: str
    surname: str
    address: str
class UserCreate(UserBase):
    password: str
class User(UserBase):
    id: int

class AnimalBase(BaseModel):
    name: str
    description: str
    age: int
    price: float
    status: str = "Available"
    type: str
    breed: str

class Animal(AnimalBase):
    id: int

class ProductBase(BaseModel):
    name: str
    price: float
    quantity: int
    description: str
    origin: str
    type: str

class Product(ProductBase):
    id: int

class OrderBase(BaseModel):
    userID: int
    animalID: int
    productID: int
    status: str = "Processing"
    price: float
    quantity: int
    type: str
    orderDate: datetime
    deliveryDate: datetime

class Order(OrderBase):
    id: int

class Config:
    from_attributes = True

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

app = FastAPI()

