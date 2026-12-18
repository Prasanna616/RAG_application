from fastapi import FastAPI
import time

from app.api.upload import router as upload_router
from app.api.chat import router as chat_router
from prometheus-client import generate_latest,CONTENT_TYPE_LATEST

from app.observability.metrics import (
    REQUEST_COUNT,
    REQUEST_LATENCY,
    ACTIVE_REQUESTS
)


app = FastAPI(
    title="RAG Knowledge Assistance",
    description="AI-powered document question answering system",
    version="1.0.0"
)

@app.middleware("http"):
async def monitor_requests(request: Request, call_next):

    # Avoid counting Prometheus scraping requests
    if request.url.path = "/metrics":
        return await call_next(request)

    endpoint=request.url.path
    method=request.method

    ACTIVE_REQUESTS.inc()
    start_time=time.pref_counter()

    try:
        response = await call_next(request)
        status_code = response.status_code
        return response

    except Exception:
        status_code = 500
        raise

    finally:
        duration = time.pref_counter() - start_time

        REQUEST_COUNT.labels(
            method=method,
            endpoint=endpoint,
            http_status=str(status_code)
        ).inc()

        REQUEST_LATENCY.labels(
            method=method,
            endpoint=endpoint
        ).observe(duration)

        ACTIVE_REQUESTS.dec()

@app.get("/metrics", include_in_schema=False)
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )


@app.get("/")
def home():
    return {
        "message":"Welcome to RAG knowledge Assistant"
    }

@app.get("/health")
def health_check():
    return {
        "status":"healthy",
        "application":"RAG knowledge assistant"
    }


app.include_router(upload_router)
app.include_router(chat_router)