import time


CACHE = {}


def get_cache(key: str, ttl_seconds: int = 20):
    """Return cached value if it exists and is not expired."""
    item = CACHE.get(key)

    if item is None:
        return None

    value, timestamp = item

    if time.time() - timestamp > ttl_seconds:
        CACHE.pop(key, None)
        return None

    return value


def set_cache(key: str, value):
    """Store value in the cache with current timestamp."""
    CACHE[key] = (value, time.time())