# Architecture

## Initial shape

This repository starts as an API-first modular monolith. FastAPI routes handle HTTP concerns, Pydantic models validate requests and responses, the service layer enforces order lifecycle rules, and a repository interface boundary isolates storage. The current in-memory repository is intentionally for local development only.

```text
HTTP client
    |
FastAPI routes --> OrderService --> OrderRepository (in-memory today)
    |
OpenAPI schema at /docs
```

## Planned evolution

- Replace process-local storage with a database-backed repository and migrations.
- Add authentication and role-based authorization before exposing order or location data.
- Accept courier position updates through a controlled event interface; avoid storing location history longer than needed.
- Introduce independently evaluated ETA and routing services behind explicit interfaces.
- Add a web/mobile tracking client and notification adapters after API contracts stabilize.

## Design constraints

- Never use production personal data in development or tests.
- Treat courier coordinates as sensitive; minimize access, precision, retention, and logging.
- Keep AI predictions advisory, measurable against simple baselines, and observable for errors and bias.
- Do not silently substitute a prediction when required inputs are missing; surface unavailable estimates clearly.

See [API contract](api-contract.md) for the initial endpoints and lifecycle.
