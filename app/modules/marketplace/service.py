from sqlalchemy.orm import Session
from app.models.marketplace import MarketplaceListing
from app.modules.currency.service import spend_currency, issue_currency
from app.core.exceptions import UnauthorizedAction

def create_listing(db: Session, seller_id, item_name, price, currency_id):
    listing = MarketplaceListing(
        seller_id=seller_id,
        item_name=item_name,
        price=price,
        currency_id=currency_id
    )
    db.add(listing)
    db.commit()
    return listing

def buy_listing(db: Session, buyer_id, listing_id):
    listing = db.query(MarketplaceListing)\
        .filter_by(id=listing_id, active=True)\
        .with_for_update()\
        .first()

    if not listing:
        raise UnauthorizedAction()

    spend_currency(db, buyer_id,
                   listing.currency_id,
                   listing.price)

    issue_currency(db,
                   listing.seller_id,
                   listing.currency_id,
                   listing.price)

    listing.active = False
    db.commit()