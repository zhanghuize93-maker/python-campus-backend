from redis_poolcon import client

if __name__ == "__main__":
    print("Redis PING:", client.ping())
