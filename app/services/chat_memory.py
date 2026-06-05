import json
from app.db.redis import redis_client


def get_history(session_id: str):
    key = f"chat:{session_id}"
    data = redis_client.get(key)

    if not data:
        return []

    return json.loads(data)


def save_message(session_id: str, role: str, content: str):
    key = f"chat:{session_id}"

    history = get_history(session_id)

    history.append({
        "role": role,
        "content": content
    })

    redis_client.set(key, json.dumps(history))