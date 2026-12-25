from fastapi import APIRouter, HTTPException, Request, status

from app.models.order import Order, OrderCreate, TrackingUpdate
from app.services.order_service import InvalidStatusTransition, OrderNotFound

router = APIRouter(prefix="/orders", tags=["orders"])


def get_order_service(request: Request):
    return request.app.state.order_service


@router.post("", response_model=Order, status_code=status.HTTP_201_CREATED)
def create_order(payload: OrderCreate, request: Request) -> Order:
    return get_order_service(request).create_order(payload)


@router.get("/{order_id}", response_model=Order)
def get_order(order_id: str, request: Request) -> Order:
    try:
        return get_order_service(request).get_order(order_id)
    except OrderNotFound as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found") from error


@router.patch("/{order_id}/tracking", response_model=Order)
def update_tracking(order_id: str, payload: TrackingUpdate, request: Request) -> Order:
    try:
        return get_order_service(request).update_tracking(order_id, payload)
    except OrderNotFound as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found") from error
    except InvalidStatusTransition as error:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(error)) from error
