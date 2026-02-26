from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from typing import List

from app.api.deps import get_db
from app.models.user import User
from app.models.marketplace import MarketplaceListing
from app.core.feature_flags import FeatureFlags
from app.core.exceptions import FeatureDisabled
from app.modules.marketplace.schemas import (
    CreateListingRequest,
    ListingResponse
)
from app.modules.marketplace.service import (
    create_listing,
    buy_listing
)
from jose import jwt
from app.core.config import settings

router = APIRouter(prefix="/marketplace", tags=["marketplace"])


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


@router.post("/list", response_model=ListingResponse)
def list_item(
    data: CreateListingRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not FeatureFlags.ENABLE_MARKETPLACE:
        raise FeatureDisabled()

    listing = create_listing(
        db,
        current_user.id,
        data.item_name,
        data.price,
        data.currency_id
    )

    return listing


@router.get("/active", response_model=List[ListingResponse])
def active_listings(
    db: Session = Depends(get_db)
):
    return db.query(MarketplaceListing)\
        .filter_by(active=True)\
        .all()


@router.post("/buy/{listing_id}")
def purchase(
    listing_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not FeatureFlags.ENABLE_MARKETPLACE:
        raise FeatureDisabled()

    buy_listing(
        db,
        current_user.id,
        listing_id
    )

    return {"status": "purchased"}