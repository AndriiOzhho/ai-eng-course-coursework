"""The memory of one conversation between requests: the earlier questions and answers, kept in Redis on the server.

A client sends only the id of the conversation, never the messages, so it cannot put words into the model's mouth.
What is kept is what the agent keeps for a session: the masked questions, the checked answers and the ids of the
sources found so far (a follow-up may cite one without searching again). Each user has their own conversations.
"""

import json


def key_of(user: str, conversation_id: str) -> str:
    return f"chat:{user}:{conversation_id}"


async def load(redis, key: str) -> dict:
    """{"history": [...], "found": [...]}; empty for a new or forgotten conversation."""
    raw = await redis.get(key)
    return json.loads(raw) if raw else {"history": [], "found": []}


async def save(redis, key: str, history: list[dict], found: list[str], ttl: int) -> None:
    await redis.set(key, json.dumps({"history": history, "found": found}, ensure_ascii=False), ex=ttl)
