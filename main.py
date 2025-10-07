import redis
import time

users = [
    {
        'id': 1,
        'name': 'Danil',
        'age': 18
    },
        {
        'id': 2,
        'name': 'Vika',
        'age': 20
    },
        {
        'id': 3,
        'name': 'Kirill',
        'age': 15
    },  
]

try:
    redis_client = redis.Redis(host='localhost', port=6379, decode_responses=True)
    for user in users:
        redis_client.hset(name=f'user:{user['id']}',mapping={'name':user['name'], 'age':user['age']})
        if user['name'] == 'Vika':
            redis_client.expire(f'user:{user['id']}', 40)
            print("✅ Пользователь добавлен с TTL 40 сек.")
        else:
            redis_client.expire(f'user:{user['id']}', 30)
            print("✅ Пользователь добавлен с TTL 30 сек.")
    for _ in range(1, 4):
        print(redis_client.hgetall(f'user:{_}'))
    time.sleep(31)
    for _ in range(1, 4):
        print(redis_client.hgetall(f'user:{_}'))
    
except Exception:
    print('Включите Redis! ("brew services start redis")')











