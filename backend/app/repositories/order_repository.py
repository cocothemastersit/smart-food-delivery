from threading import RLock

from app.models.order import Order


class InMemoryOrderRepository:
    """Process-local storage for development; orders disappear when the API restarts."""

    def __init__(self) -> None:
        self._orders: dict[str, Order] = {}
        self._lock = RLock()

    def save(self, order: Order) -> Order:
        with self._lock:
            self._orders[order.id] = order
        return order

    def get(self, order_id: str) -> Order | None:
        with self._lock:
            return self._orders.get(order_id)
