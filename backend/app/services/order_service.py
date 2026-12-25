from app.models.order import Order, OrderCreate, OrderStatus, TrackingUpdate
from app.repositories.order_repository import InMemoryOrderRepository


class OrderNotFound(Exception):
    pass


class InvalidStatusTransition(Exception):
    pass


_ALLOWED_TRANSITIONS = {
    OrderStatus.RECEIVED: {OrderStatus.PREPARING, OrderStatus.CANCELLED},
    OrderStatus.PREPARING: {OrderStatus.PICKED_UP, OrderStatus.CANCELLED},
    OrderStatus.PICKED_UP: {OrderStatus.DELIVERED},
    OrderStatus.DELIVERED: set(),
    OrderStatus.CANCELLED: set(),
}


class OrderService:
    def __init__(self, repository: InMemoryOrderRepository) -> None:
        self._repository = repository

    def create_order(self, payload: OrderCreate) -> Order:
        order = Order(restaurant_id=payload.restaurant_id)
        return self._repository.save(order)

    def get_order(self, order_id: str) -> Order:
        order = self._repository.get(order_id)
        if order is None:
            raise OrderNotFound(order_id)
        return order

    def update_tracking(self, order_id: str, update: TrackingUpdate) -> Order:
        order = self.get_order(order_id)
        if (
            update.status is not None
            and update.status != order.status
            and update.status not in _ALLOWED_TRANSITIONS[order.status]
        ):
            raise InvalidStatusTransition(
                f"Cannot transition order from '{order.status}' to '{update.status}'"
            )
        updated = order.model_copy(
            update={
                "status": update.status if update.status is not None else order.status,
                "courier_location": (
                    update.courier_location
                    if update.courier_location is not None
                    else order.courier_location
                ),
                "estimated_delivery_minutes": (
                    update.estimated_delivery_minutes
                    if update.estimated_delivery_minutes is not None
                    else order.estimated_delivery_minutes
                ),
            }
        )
        return self._repository.save(updated)
