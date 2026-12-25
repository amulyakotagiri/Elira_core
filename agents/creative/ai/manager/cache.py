from dataclasses import dataclass
from datetime import datetime, timedelta
from hashlib import sha256

from ai.response import AIResponse
from ai.manager.request import AIRequest


@dataclass
class CacheEntry:

    key: str

    response: AIResponse

    created_at: datetime

    expires_at: datetime


class ResponseCache:
    """
    In-memory response cache.

    Later this can be replaced by Redis,
    SQLite, or DiskCache without changing
    AIManager.
    """

    def __init__(self):

        self.cache = {}

    def build_key(

        self,

        request: AIRequest,

        model: str

    ):

        text = (
            request.user_prompt
            + request.system_prompt
            + request.capability.value
            + model
            + str(request.temperature)
            + str(request.max_tokens)
        )

        return sha256(

            text.encode("utf-8")

        ).hexdigest()

    def get(

        self,

        key: str

    ):

        entry = self.cache.get(key)

        if entry is None:

            return None

        if datetime.now() > entry.expires_at:

            del self.cache[key]

            return None

        return entry.response

    def put(

        self,

        key: str,

        response: AIResponse,

        ttl_minutes=30

    ):

        self.cache[key] = CacheEntry(

            key=key,

            response=response,

            created_at=datetime.now(),

            expires_at=(
                datetime.now()
                + timedelta(
                    minutes=ttl_minutes
                )
            )

        )

    def clear(self):

        self.cache.clear()

    def size(self):

        return len(self.cache)