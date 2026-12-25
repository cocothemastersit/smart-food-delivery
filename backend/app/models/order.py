from datetime import datetime, timezone
from enum import StrEnum
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class OrderStatus(StrEnum):
    RECEIVED = "received"
    PREPARING = "preparing"
    PICKED_UP = "picked_up"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class Coordinates(BaseModel):
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)


class OrderCreate(BaseModel):
    restaurant_id: str = Field(min_length=1, max_length=100)


class TrackingUpdate(BaseModel):
    status: OrderStatus | None = None
    courier_location: Coordinates | None = None
    estimated_delivery_minutes: int | None = Field(default=None, ge=0, le=1440)


class Order(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str = Field(default_factory=lambda: str(uuid4()))
    restaurant_id: str
    status: OrderStatus = OrderStatus.RECEIVED
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    courier_location: Coordinates | None = None
    estimated_delivery_minutes: int | None = None
