from fastapi import FastAPI, Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from models import Base, Transaction

# 1. DATABASE CONNECTION 
DATABASE_URL = "postgresql://postgres:1234@localhost:5432/sentinel_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create the tables in PostgreSQL automatically
Base.metadata.create_all(bind=engine)

app = FastAPI(title="SentinelStream Fraud Engine")

# Dependency to get a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "SentinelStream API is Online", "status": "Ready"}

@app.post("/transaction")
async def create_transaction(
    amount: float, 
    location: str, 
    idempotency_key: str, 
    user_id: int,  # Added this parameter
    db: Session = Depends(get_db)
):
    # 2. SAVE TO IMMUTABLE LEDGER
    new_tx = Transaction(
        amount=amount, 
        location=location, 
        idempotency_key=idempotency_key,
        user_id=user_id, # Link the transaction to the user
        risk_score=0.1, 
        status="Received"
    )
    
    db.add(new_tx)
    db.commit()
    db.refresh(new_tx)
    
    return {
        "status": "Success",
        "transaction_id": new_tx.id,
        "user_id": new_tx.user_id,
        "risk_score": new_tx.risk_score
    }

@app.get("/history/{user_id}")
def get_transaction_history(user_id: int, db: Session = Depends(get_db)):
    """FR2: Retrieve all transactions for a specific user"""
    history = db.query(Transaction).filter(Transaction.user_id == user_id).all()
    return history

@app.get("/balance/{user_id}")
def get_balance(user_id: int, db: Session = Depends(get_db)):
    """FR3: Calculate current balance from ledger"""
    transactions = db.query(Transaction).filter(Transaction.user_id == user_id).all()
    total_balance = sum(t.amount for t in transactions)
    return {"user_id": user_id, "current_balance": total_balance}