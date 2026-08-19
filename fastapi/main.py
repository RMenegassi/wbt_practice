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
class User(UserCreate):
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

# User CRUD Routes

# Create an user on DB
@app.post("/users/", response_model = User)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(UserDB).filter(UserDB.email == user.email).first()

    if db_user:
        raise HTTPException(status_code = 400, detail = "Email already registered")

    hashed_password = pwd_context.hash(user.password)
    db_user = UserDB(
        name = user.name,
        surname = user.surname,
        address = user.address,
        email = user.email,
        password = hashed_password,
        role = user.role
    )

    try:
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code = 400, detail = str(e))

# Return list with all users
@app.get("/users/", response_model = List[User])
def read_all_users(db: Session = Depends(get_db)):
    db_users = db.query(UserDB).all()

    return db_users

# Return specific user by ID
@app.get("/users/{user_id}", response_model = User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(UserDB).filter(UserDB.id == user_id).first()

    if db_user is None:
        raise HTTPException(status_code = 400, detail = "User not found")

    return db_user

# Delete an user
@app.delete("/users/{user_id}", response_model = int)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(UserDB).filter(UserDB.id == user_id).first()

    if db_user is None:
        raise HTTPException(status_code = 400, detail= "User not found")

    try:
        db.delete(db_user)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code = 400, detail= str(e))

    return db_user.id

# Update an User
@app.patch("/users/{user_id}", response_model = User)
def update_user(user_id: int, user: User, db: Session = Depends(get_db)):
    db_user = db.query(UserDB).filter(UserDB.id == user_id)

    if db_user.first() is None:
        raise HTTPException(status_code = 400, detail = "User not found")

    hashed_password = pwd_context.hash(user.password)

    db_user.update({
        UserDB.address: user.address,
        UserDB.email: user.email,
        UserDB.name: user.name,
        UserDB.surname: user.surname,
        UserDB.password: hashed_password,
        UserDB.role: user.role
    })

    db_user = db_user.first()

    try:
        db.commit()
        db.refresh(db_user)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code = 400, detail = str(e))
    

    return db_user



# Animals CRUD Routes

# Create an animal
@app.post("/animals/", response_model = Animal)
def create_animal(animal: AnimalBase, db: Session = Depends(get_db)):
    db_animal = db.query(AnimalsDB).filter(AnimalsDB.name == animal.name).first()

    if db_animal:
        raise HTTPException(status_code = 400, detail = "Animal already exist")

    db_animal = AnimalsDB(
        name = animal.name,
        description = animal.description,
        age = animal.age,
        price = animal.price,
        status = animal.status,
        type = animal.type,
        breed = animal.breed
    )

    try:
        db.add(db_animal)
        db.commit()
        db.refresh(db_animal)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code = 400, detail = str(e))

    return db_animal

# Update an animal
@app.patch("/animals/{animal_id}", response_model = Animal)
def update_animal(animals_id: int, animal: Animal, db: Session = Depends(get_db)):
    db_animal = db.query(AnimalsDB).filter(AnimalsDB.id == animals_id)

    if db_animal.first() is None:
        raise HTTPException(status_code = 400, detail = "Animal not found")

    db_animal.update({
        AnimalsDB.name: animal.name,
        AnimalsDB.description: animal.description,
        AnimalsDB.age: animal.age,
        AnimalsDB.price: animal.price,
        AnimalsDB.status: animal.status,
        AnimalsDB.type: animal.type,
        AnimalsDB.breed: animal.breed
        }
    )

    db_animal = db_animal.first()

    try:
        db.commit()
        db.refresh(db_animal)
    except Exception as e:
        raise HTTPException(status_code = 400, detail = str(e))

    return db_animal

# Delete an animal
@app.delete("/animals/{animal_id}", response_model = int)
def remove_animal(animal_id: int, db: Session = Depends(get_db)):
    db_animal =  db.query(AnimalsDB).filter(AnimalsDB.id == animal_id).first()

    if db_animal is None:
       raise HTTPException(status_code = 400, detail= "Animal not found")

    try:
       db.delete(db_animal)
       db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code = 400, detail= str(e))

    return db_animal.id

# Return an animal
@app.get("/animals/{animals_id}", response_model = Animal)
def read_animal(animals_id: int, db: Session = Depends(get_db)):
    db_animal = db.query(AnimalsDB).filter(AnimalsDB.id == animals_id).first()

    if db_animal is None:
       raise HTTPException(status_code = 400, detail= "Animal not found")

    return db_animal

# Return a list with all animals
@app.get("/animals/", response_model = List[Animal])
def read_all_animals(db: Session = Depends(get_db)):
    db_animals = db.query(AnimalsDB).all()

    return db_animals

# Products CRUD Routes


@app.post("/products/", response_model = Product)
def create_product(product: ProductBase, db: Session = Depends(get_db)):
    db_product = db.query(ProductsDB).filter(ProductsDB.name == product.name).first()

    if db_product:
        raise HTTPException(status_code = 400, detail= "Product already exist")

    db_product = ProductsDB(
        name = product.name,
        price = product.price,
        quantity = product.quantity,
        description = product.description,
        origin = product.origin,
        type = product.type
    )

    try:
        db.add(db_product)
        db.commit()
        db.refresh(db_product)

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code = 400, detail = str(e))

    return db_product

@app.get("/products/{product_id}", response_model = Product)
def read_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(ProductsDB).filter(ProductsDB.id == product_id).first()

    if db_product is None:
        raise HTTPException(status_code = 400, detail = "Product not found")

    return db_product

@app.get("/products/", response_model = List[Product])
def read_all_products(db: Session = Depends(get_db)):
    db_products = db.query(ProductsDB).all()

    return db_products

@app.patch("/products/{product_id}", response_model = Product)
def update_product(product_id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(ProductsDB).filter(ProductsDB.id == product_id)

    if db_product.first() is None:
        raise HTTPException(status_code = 400, detail = "Product not found")

    db_product.update({
        ProductsDB.id: product.id,
        ProductsDB.name: product.name,
        ProductsDB.origin: product.origin,
        ProductsDB.description: product.description,
        ProductsDB.price: product.price,
        ProductsDB.quantity: product.quantity,
        ProductsDB.type: product.type
    })

    db_product = db_product.first()

    try:
        db.commit()
        db.refresh(db_product)
    except Exception as e:
        raise HTTPException(status_code = 400, detail = str(e))

    return db_product

@app.delete("/products/{product_id}", response_model = int)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(ProductsDB).filter(ProductsDB.id == product_id).first()

    if db_product is None:
        raise HTTPException(status_code = 400, detail = "Product not found")

    try:
        db.delete(db_product)    
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code = 400, detail = str(e))

    return db_product.id