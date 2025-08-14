import redis
from config import DEFAULT_REDIS_TTL

def get_redis_client():
    return redis.Redis(host='localhost', port=6379, db=0)


def get_cached_data(key):
    with get_redis_client() as client:
        return client.get(key)
    
def set_cached_data(key, value):
    with get_redis_client() as client:
        client.setex(key, DEFAULT_REDIS_TTL, value)
