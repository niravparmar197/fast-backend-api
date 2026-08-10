# Fast Backend API

A simple FastAPI backend for managing patient records.

## Requirements

- Python 3.10+

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running the app

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

Interactive API docs: `http://127.0.0.1:8000/docs`

## Endpoints

| Method | Path                    | Description         |
|--------|-------------------------|----------------------|
| GET    | `/`                     | Root health message  |
| GET    | `/health`               | Health check         |
| GET    | `/patients/`            | List patients (paginated via `page`, `limit`) |
| GET    | `/patients/{patient_id}`| Get a single patient |
| POST   | `/patients/`            | Create a patient     |
| PUT    | `/patients/{patient_id}`| Update a patient     |
| DELETE | `/patients/{patient_id}`| Delete a patient     |

### Response format

All endpoints return:

```json
{
  "success": true,
  "message": "...",
  "data": { ... }
}
```

Errors are returned as standard FastAPI error responses with an appropriate HTTP status code (`404` for not found, `500` for unexpected errors).
