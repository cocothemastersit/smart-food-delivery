# API contract (initial)

Interactive OpenAPI documentation is served at `/docs` while the development server is running. All order routes use the `/api/v1` prefix.

## Health

- `GET /health` returns `{ "status": "ok" }`.

## Orders

- `POST /api/v1/orders` accepts `{ "restaurant_id": "restaurant-demo" }`; returns the created order with HTTP 201.
- `GET /api/v1/orders/{order_id}` returns the order, or HTTP 404 if it does not exist.
- `PATCH /api/v1/orders/{order_id}/tracking` accepts any of `status`, `courier_location` (`latitude`, `longitude`), and `estimated_delivery_minutes`; returns the updated order.

Valid status progression is `received -> preparing -> picked_up -> delivered`. Orders may be cancelled from `received` or `preparing`. Invalid transitions return HTTP 409; invalid coordinates or ETA values return HTTP 422.

This contract is an unauthenticated development scaffold with volatile in-memory storage. Do not expose it to the public internet or send real customer or courier data until authentication, authorization, persistence, rate limiting, and privacy controls have been implemented.
