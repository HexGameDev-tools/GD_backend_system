import uuid
from sqlalchemy import Column, String, Numeric, Boolean, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.db.base import Base

class MarketplaceListing(Base):
    __tablename__ = "marketplace_listings"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    seller_id = Column(String, ForeignKey("users.id"))
    item_name = Column(String, nullable=False)
    price = Column(Numeric(18, 8))
    currency_id = Column(String, ForeignKey("currencies.id"))
    active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

