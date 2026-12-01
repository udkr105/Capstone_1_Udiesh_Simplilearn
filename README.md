# NetPulse

NetPulse is a small, single-process FastAPI modular monolith. It models device status; it does not ping devices or persist data. Devices and alerts are cleared when the application process restarts. Run one server process for a shared in-memory state.

## Setup and start

From the NetPulse project directory on Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for the six endpoints or http://127.0.0.1:8000/openapi.json for their schema. FastAPI generates OpenAPI from the route declarations, response codes, and Pydantic models; Swagger UI displays that schema.

## Swagger walkthrough

Restart the server for a clean state, then use **Try it out** in `/docs`:

1. POST `/devices` with the following body; expect 201:

   ```json
   {"device_id":"RTR-101","name":"Branch Router","device_type":"router","ip_address":"192.168.10.1","status":"online"}
   ```

2. PATCH `/devices/{device_id}/status` with `RTR-101` as the path parameter and `{"status":"offline"}` as the body; expect 200 and offline status.
3. GET `/alerts`; expect one alert for `RTR-101`. Repeat the PATCH and GET; the alert count remains one. Registering `RTR-101` again returns 409. If that ID already exists, restart the server or use `RTR-102`.

Invalid device types, statuses, or IPv4 addresses return 422. Missing devices return 404. GET `/health` returns `{"status":"ok"}`.

## Tests

```bash
python -m pytest -q
```

## Architecture

- Routes validate HTTP requests and translate service errors into HTTP responses.
- The service enforces duplicate, missing-device, and status-transition rules without HTTP or database logic.
- The repository owns the in-memory device dictionary and alert list, returning copies to protect stored data.
- The event function creates a UTC-stamped offline alert and saves it through the repository.

These modules are deployed together as one application, making this a modular monolith. A future database repository can implement the same methods and be injected into the service, preserving its business rules; its persistence and concurrency behavior would need appropriate implementation and tests.