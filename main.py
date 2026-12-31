from fastapi import FastAPI

app = FastAPI(
    title="SupplyFlow Auth Service",
    description="Authentication and Identity API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "SupplyFlow Auth Service is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }