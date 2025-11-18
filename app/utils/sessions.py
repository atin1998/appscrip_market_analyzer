
import uuid
import time


SESSIONS = {}


def new_session(owner: str) -> str:
    sid = str(uuid.uuid4())
    SESSIONS[sid] = {
        "owner": owner,
        "created_at": time.time(),
        "requests": 1,
    }
    return sid


def increment_session(session_id: str):
    if session_id in SESSIONS:
        SESSIONS[session_id]["requests"] += 1
