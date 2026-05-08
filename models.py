from sqlalchemy import Column, Integer, Float, String, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
import datetime

Base = declarative_base()

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    # The Idempotency Key prevents double-charging 
    idempotency_key = Column(String, unique=True, index=True, nullable=False) 
    user_id = Column(Integer, index=True)
    amount = Column(Float, nullable=False)
    location = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    # Risk Score from ML Integration (0.0 to 1.0) 
    risk_score = Column(Float, default=0.0)
    # Status flags for fraud engine [cite: 82]
    is_flagged = Column(Boolean, default=False)
    status = Column(String, default="Pending") # Approved/Declined