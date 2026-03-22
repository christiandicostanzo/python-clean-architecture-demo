import json
from typing import Any, Optional
from redis import Redis
from infrastructure.cache.i_cache import ICache


class RedisCache(ICache):
    def __init__(self, redis_client: Redis):
        self.redis_client = redis_client

    def get(self, key: str) -> Optional[Any]:
        value = self.redis_client.get(key)
        if value is None:
            return None
        try:
            return json.loads(value)
        except (json.JSONDecodeError, TypeError):
            return value

    def put(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        serialized = json.dumps(value) if not isinstance(value, str) else value
        if ttl:
            self.redis_client.setex(key, ttl, serialized)
        else:
            self.redis_client.set(key, serialized)

    def update(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        if not self.exists(key):
            return False
        self.put(key, value, ttl)
        return True

    def delete(self, key: str) -> bool:
        return self.redis_client.delete(key) > 0

    def exists(self, key: str) -> bool:
        return self.redis_client.exists(key) > 0

    def delete_by_pattern(self, pattern: str) -> bool:
        keys = self.redis_client.keys(pattern)
        if keys:
            return self.redis_client.delete(*keys) > 0
        return False
