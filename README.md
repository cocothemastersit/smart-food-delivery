# Smart Food Delivery

Open-source, AI-ready food delivery tracking and optimization platform. This repository starts with a small, runnable API foundation; routing predictions and customer-facing applications are planned rather than claimed as implemented.

## What we're building

A privacy-conscious platform to make food delivery more predictable for customers, restaurants, and couriers:

- Track an order through preparation, pickup, and delivery.
- Record courier coordinates and estimated delivery time (ETA).
- Provide an API foundation for future ETA prediction and route optimization.
- Keep integrations modular so maps, restaurant systems, and notification providers can be added independently.

## Project status

**Early development.** The initial API supports creating and retrieving orders, plus updating tracking status/location/ETA. It uses an in-memory repository for local development; data is not persisted, and authentication is not yet implemented. Do not use it for real customer or operational data.

## Repository layout

```text
backend/                 FastAPI application and domain logic
  app/
    api/routes/          Health and order endpoints
    models/              Request/response schemas
    repositories/         Storage abstractions and in-memory implementation
    services/             Order lifecycle and tracking logic
  tests/                 API and service tests
docs/                    Architecture and API contract
.github/                 CI, issue forms, and pull request template
Dockerfile               Container image for the API
docker-compose.yml       Local API development
pyproject.toml           Python dependencies and tool configuration
```

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
python -m pip install -e ".[dev]"
uvicorn app.main:app --reload --app-dir backend
```

The API is available at `http://localhost:8000`; interactive OpenAPI docs are at `/docs`.

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/api/v1/orders \\
  -H 'Content-Type: application/json' \\
  -d '{"restaurant_id":"restaurant-demo"}'
```

Run the test suite with `pytest`. For Docker, run `docker compose up --build`.

## Development roadmap

1. Establish order lifecycle and API contracts (current foundation).
2. Add persistent storage, migrations, and authenticated customer/courier roles.
3. Add event-based location updates and a live tracking client.
4. Build baseline ETA estimation and route optimization with measurable evaluation datasets.
5. Add notifications, observability, deployment guidance, and provider integrations.

See [architecture](docs/architecture.md), [API contract](docs/api-contract.md), and [contribution guide](CONTRIBUTING.md). Contributions of code, documentation, testing, and design are welcome.

## Safety and privacy

Use synthetic data only. Never commit API keys, precise real-world customer addresses, personal information, or production location traces. See [SECURITY.md](SECURITY.md) for reporting vulnerabilities.
