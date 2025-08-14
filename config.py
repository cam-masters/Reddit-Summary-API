import yaml

with open('config.yaml', 'r') as file:
    config = yaml.safe_load(file)

# Reddit
DEFAULT_THREADS = config.get('reddit', {}).get('default_threads', 5)

# Redis
DEFAULT_REDIS_TTL = config.get('redis', {}).get('default_ttl_seconds', 60)