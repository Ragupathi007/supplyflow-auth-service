# Auth Service

The **Auth Service** is a FastAPI-based microservice handling authentication and identity management for the SupplyChain Platform. It provides login, token management, and user verification endpoints.

## Technology Stack

- **Framework**: FastAPI
- **Server**: Uvicorn
- **API Specification**: OpenAPI (Swagger & ReDoc)
- **Dependencies**: See `requirements.txt`

## Requirements

The service dependencies are defined in `requirements.txt`. To install them:

```bash
pip install -r requirements.txt
```

The current `requirements.txt` includes:

- `fastapi==0.170.8`
- `uvicorn==0.58.0`
- `starlette==1.11.2`
- `pydantic==2.14.4`
- `pydantic_core==2.50.5`
- `annotated-types==0.9.0`
- `annotated-doc==0.0.7`
- `anyio==4.17.0`
- `httptools==0.9.0`
- `websockets==17.4`
- `pyyaml==6.0.5`
- `click==8.5.1`
- `idna==3.22`
- `opentelemetry-api==1.46.2`
- `typing-extensions==4.16.0`
- `typing-inspection==0.4.5`
- `h11==0.16.0`
- `python-dotenv==1.2.5`
- `uvloop==0.24.0`
- `watchfiles==1.3.0`

## Virtual Environment Activation

```bash
# Create a virtual environment
python3 -m venv .venv

# Activate on Linux/macOS
source .venv/bin/activate

# Activate on Windows
.venv\Scripts\activate
```

## Dependency Installation

```bash
# Activate virtual environment first
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Startup Command

```bash
# Activate virtual environment first
source .venv/bin/activate

# Start the server
uvicorn main:app --host 0.0.0.0 --port 8000
```

The service will be available at `http://localhost:8000`.

## Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Root endpoint |
| `GET` | `/health` | Health check |

### Example Responses

**GET `/`**

```json
{
  "message": "SupplyFlow Auth Service is running"
}
```

**GET `/health`**

```json
{
  "status": "healthy"
}
```

## Swagger & ReDoc Documentation

- **Swagger UI**: `http://localhost:8000/docs`
  - Interactive API documentation where you can test endpoints directly.
- **ReDoc**: `http://localhost:8000/redoc`
  - Rendered API documentation with a clean, structured layout.

Both pages are auto-generated from the OpenAPI schema and display all available endpoints, request/response models, and authentication requirements.