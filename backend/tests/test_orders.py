from fastapi.testclient import TestClient

from app.main import create_app

client = TestClient(create_app())


def test_create_and_retrieve_order() -> None:
    response = client.post("/api/v1/orders", json={"restaurant_id": "restaurant-demo"})
    assert response.status_code == 201
    created = response.json()
    assert created["restaurant_id"] == "restaurant-demo"
    assert created["status"] == "received"

    retrieved = client.get(f"/api/v1/orders/{created['id']}")
    assert retrieved.status_code == 200
    assert retrieved.json()["id"] == created["id"]


def test_update_tracking_and_status() -> None:
    created = client.post("/api/v1/orders", json={"restaurant_id": "restaurant-demo"}).json()
    response = client.patch(
        f"/api/v1/orders/{created['id']}/tracking",
        json={
            "status": "preparing",
            "courier_location": {"latitude": 37.7749, "longitude": -122.4194},
            "estimated_delivery_minutes": 25,
        },
    )
    assert response.status_code == 200
    assert response.json()["status"] == "preparing"
    assert response.json()["estimated_delivery_minutes"] == 25


def test_reject_invalid_status_transition() -> None:
    created = client.post("/api/v1/orders", json={"restaurant_id": "restaurant-demo"}).json()
    response = client.patch(
        f"/api/v1/orders/{created['id']}/tracking", json={"status": "delivered"}
    )
    assert response.status_code == 409


def test_unknown_order_returns_not_found() -> None:
    response = client.get("/api/v1/orders/not-a-real-order")
    assert response.status_code == 404
