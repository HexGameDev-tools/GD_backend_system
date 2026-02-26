from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from decimal import Decimal

from app.api.deps import get_db
from app.models.user import User
from app.models.currency import Currency
from app.core.feature_flags import FeatureFlags
from app.core.exceptions import FeatureDisabled
from app.core.security import create_access_token
from app.modules.currency.schemas import (
    CreateCurrencyRequest,
    IssueCurrencyRequest,
    TransferRequest,
    BalanceResponse
)
from app.modules.currency.service import (
    get_balance,
    issue_currency,
    spend_currency
)
from jose import jwt
from app.core.config import settings

router = APIRouter(prefix="/currency", tags=["currency"])


def get_current_user(token: str = Header(...), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )
        user = db.query(User).get(payload["sub"])
        if not user:
            raise HTTPException(status_code=401)
        return user
    except:
        raise HTTPException(status_code=401)


@router.post("/create")
def create_currency(
    data: CreateCurrencyRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not current_user.is_admin:
        raise HTTPException(status_code=403)

    currency = Currency(name=data.name)
    db.add(currency)
    db.commit()
    db.refresh(currency)

    return currency


@router.post("/issue")
def admin_issue(
    data: IssueCurrencyRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not FeatureFlags.ENABLE_CURRENCY:
        raise FeatureDisabled()

    if not current_user.is_admin:
        raise HTTPException(status_code=403)

    issue_currency(
        db,
        data.user_id,
        data.currency_id,
        data.amount
    )

    return {"status": "issued"}


@router.get("/balance/{currency_id}", response_model=BalanceResponse)
def balance(
    currency_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not FeatureFlags.ENABLE_CURRENCY:
        raise FeatureDisabled()

    bal = get_balance(db, current_user.id, currency_id)

    return BalanceResponse(
        currency_id=currency_id,
        balance=bal
    )


@router.post("/transfer")
def transfer(
    data: TransferRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not FeatureFlags.ENABLE_USER_TRANSFER:
        raise FeatureDisabled()

    # Deduct from sender
    spend_currency(
        db,
        current_user.id,
        data.currency_id,
        data.amount
    )

    # Credit recipient
    issue_currency(
        db,
        data.recipient_id,
        data.currency_id,
        data.amount
    )

    return {"status": "transferred"}