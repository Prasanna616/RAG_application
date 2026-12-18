from pronetheus-client import Counter, Histrogram, Gauge

#Total HTTP request
REQUEST_COUNT = Counter(
    "rag_http_requests_total",
    "Total number of HTTP requests",
     ["method", "endpoint", "http_status"]
)

#HTTP request duration
REQUEST_LATENCY = Histrogram(
    "rag_http_request_duration_seconds",
    "HTTP request processing duration",
    ["method", "endpoint"]
)

#Number of request currently being processed
ACTIVE_REQUESTS = Gauge(
    "rag_active_requests",
    "Number of active HTTP requests"
)