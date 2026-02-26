from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.currency import Transaction, Output
from app.core.exceptions import InsufficientFunds

def get_balance(db: Session, user_id: str, currency_id: str):
    return db.query(
        func.coalesce(func.sum(Output.amount), 0)
    ).filter_by(
        user_id=user_id,
        spent=False
    ).scalar()

def issue_currency(db: Session, user_id, currency_id, amount):
    tx = Transaction(currency_id=currency_id, type="issue")
    db.add(tx)
    db.flush()

    output = Output(
        transaction_id=tx.id,
        user_id=user_id,
        amount=amount
    )
    db.add(output)
    db.commit()

def spend_currency(db: Session, user_id, currency_id, amount):
    balance = get_balance(db, user_id, currency_id)
    if balance < amount:
        raise InsufficientFunds()