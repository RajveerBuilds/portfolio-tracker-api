from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import Base, engine
from .models import User, Portfolio
from .schemas import UserCreate, Login, StockAdd
from .auth import hash_password, verify_password, create_token
from .services import calculate_portfolio
from .dependencies import get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Portfolio Tracker API")


@app.post("/auth/register")
def register(user: UserCreate, db: Session = Depends(get_db)):

    existing = db.query(User).filter(User.username == user.username).first()

    if existing:
        raise HTTPException(400, "Username already exists")

    db_user = User(
        username=user.username,
        password=hash_password(user.password)
    )

    db.add(db_user)
    db.commit()

    return {"message": "User created"}


@app.post("/auth/login")
def login(data: Login, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.username == data.username).first()

    if not user or not verify_password(data.password, user.password):
        raise HTTPException(401, "Invalid credentials")

    token = create_token({"user_id": user.id})

    return {"access_token": token}


@app.post("/portfolio/add-stock/{user_id}")
def add_stock(user_id: int, stock: StockAdd, db: Session = Depends(get_db)):

    item = Portfolio(
        symbol=stock.symbol,
        quantity=stock.quantity,
        buy_price=stock.buy_price,
        owner_id=user_id
    )

    db.add(item)
    db.commit()

    return {"message": "Stock added"}


@app.get("/portfolio/value/{user_id}")
def portfolio_value(user_id: int, db: Session = Depends(get_db)):

    stocks = db.query(Portfolio).filter(Portfolio.owner_id == user_id).all()

    return calculate_portfolio(stocks)