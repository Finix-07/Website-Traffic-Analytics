from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from elasticsearch import Elasticsearch

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

es = Elasticsearch("http://elasticsearch:9200")

INDEX = "traffic_metrics"

@app.get("/")
def root():
    return {"message": "Web Traffic Analytics API"}

@app.get("/top-pages")
def top_pages():
    query = {
        "size": 0,
        "aggs": {
            "url_count": {
                "terms": {"field": "url.keyword", "size": 10}
            }
        }
    }

    res = es.search(index=INDEX, body=query)

    buckets = res["aggregations"]["url_count"]["buckets"]

    return [{"url": b["key"], "count": b["doc_count"]} for b in buckets]


@app.get("/traffic")
def traffic():
    query = {
        "size": 0,
        "aggs": {
            "url_count": {
                "terms": {"field": "url.keyword", "size": 20}
            }
        }
    }

    res = es.search(index=INDEX, body=query)

    buckets = res["aggregations"]["url_count"]["buckets"]

    return [{"url": b["key"], "count": b["doc_count"]} for b in buckets]

@app.get("/status-codes")
def status_codes():

    query = {
        "size": 0,
        "aggs": {
            "status_count": {
                "terms": {"field": "status.keyword"}
            }
        }
    }

    res = es.search(index=INDEX, body=query)

    buckets = res["aggregations"]["status_count"]["buckets"]

    return [{"status": b["key"], "count": b["doc_count"]} for b in buckets]
@app.get("/top-ips")
def top_ips():

    query = {
        "size": 0,
        "aggs": {
            "ip_count": {
                "terms": {"field": "ip.keyword", "size": 10}
            }
        }
    }

    res = es.search(index=INDEX, body=query)

    buckets = res["aggregations"]["ip_count"]["buckets"]

    return [{"ip": b["key"], "count": b["doc_count"]} for b in buckets]

@app.get("/traffic-rate")
def traffic_rate():
    query = {
        "size": 0,
        "query": {
            "range": {
                "timestamp": {
                    "gte": "now-5m",
                    "lte": "now"
                }
            }
        },
        "aggs": {
            "requests_per_second": {
                "date_histogram": {
                    "field": "timestamp",
                    "fixed_interval": "1s",
                    "min_doc_count": 0,
                    "extended_bounds": {
                        "min": "now-5m",
                        "max": "now"
                    }
                }
            }
        }
    }

    res = es.search(index=INDEX, body=query)

    buckets = res["aggregations"]["requests_per_second"]["buckets"]

    return [
        {
            "time": b["key_as_string"],
            "count": b["doc_count"]
        }
        for b in buckets
    ]

@app.get("/live-traffic")
def live_traffic():

    query = {
        "size": 0,
        "aggs": {
            "last_minute": {
                "date_histogram": {
                    "field": "timestamp",
                    "fixed_interval": "1s"
                }
            }
        }
    }

    res = es.search(index=INDEX, body=query)

    buckets = res["aggregations"]["last_minute"]["buckets"]

    return [
        {
            "time": b["key_as_string"],
            "count": b["doc_count"]
        }
        for b in buckets
    ]