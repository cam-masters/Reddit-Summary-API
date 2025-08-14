import yaml

with open('config.yaml', 'r') as file:
    config = yaml.safe_load(file)

DEFAULT_THREADS = config.get('reddit', {}).get('default_threads', 5)