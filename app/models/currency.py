import uuid
from sqlalchemy import Column, String, Boolean, ForeignKey, DateTime, Numeric
from sqlalchemy.sql import func
from app.db.base import Base

class Currency(Base):
    __tablename__ = "currencies"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, unique=True, nullable=False)


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    currency_id = Column(String, ForeignKey("currencies.id"))
    type = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Output(Base):
    __tablename__ = "outputs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    transaction_id = Column(String, ForeignKey("transactions.id"))
    user_id = Column(String, ForeignKey("users.id"))
    amount = Column(Numeric(18, 8), nullable=False)
    spent = Column(Boolean, default=False)

def get_balance(db, user_id, currency_id):
    from sqlalchemy import func
    return db.query(func.coalesce(func.sum(Output.amount), 0))\
        .filter_by(user_id=user_id,
                   spent=False)\
        .scalar()