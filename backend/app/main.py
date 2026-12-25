from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.api.routes.orders import router as orders_router
from app.repositories.order_repository import InMemoryOrderRepository
from app.services.order_service import OrderService


def create_app(order_service: OrderService | None = None) -> FastAPI:
    application = FastAPI(
        title="Smart Food Delivery API",
        description="Early API foundation for food delivery order tracking.",
        version="0.1.0",
    )
    application.state.order_service = order_service or OrderService(InMemoryOrderRepository())
    application.include_router(health_router)
    application.include_router(orders_router, prefix="/api/v1")
    return application


app = create_app()
