
import time
from fastapi import Header, HTTPException


API_KEYS = {
    "demo-key-1": {"owner": "developer", "quota": 1000},
}


RATE_LIMIT_WINDOW = 60     
RATE_LIMIT_REQUESTS = 30     


_rate_counters = {}


async def verify_api_key(x_api_key: str = Header(...)):

    if x_api_key not in API_KEYS:
        raise HTTPException(status_code=401, detail="Invalid API key")

    now = int(time.time())
    window = now - (now % RATE_LIMIT_WINDOW)

   
    counter = _rate_counters.setdefault(
        x_api_key,
        {"window": window, "count": 0}
    )

    if counter["window"] != window:
        counter["window"] = window
        counter["count"] = 0

  
    counter["count"] += 1

    if counter["count"] > RATE_LIMIT_REQUESTS:
        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded. Try again later."
        )

    return x_api_key
