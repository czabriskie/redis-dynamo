import redis
from time import sleep
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

TTL = 5 # Time to live in seconds
def set_key_value(key, value, ex=TTL):
    redis_client.set(key, value, ex)

def get_key_value(key):
    return redis_client.get(key)


if __name__ == "__main__":
    set_key_value('example_key', 'example_value')
    value = get_key_value('example_key')
    print(f'The value for "example_key" is: {value.decode("utf-8")}')
    sleep(TTL + 1)
    value = get_key_value('example_key')
    print(f'After TTL expiration, the value for "example_key" is: {value}')