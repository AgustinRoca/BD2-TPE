import os

import psycopg2
import redis

# Postgres
print("Trying to open Postgres connection")
con = psycopg2.connect(database=os.getenv("PG_DB", "postgres"), user=os.getenv("PG_USER", "postgres"),
                       password=os.getenv("PG_PASS", "password"), host=os.getenv("PG_HOST", "127.0.0.1"),
                       port=os.getenv("PG_PORT", "5432"))
print("Postgres connected successfully")
con.close()

# Redis
print("Trying to open Redis connection")
r = redis.StrictRedis(host=os.getenv("REDIS_HOST", "localhost"), port=int(os.getenv("REDIS_PORT", "6379")),
                      db=int(os.getenv("REDIS_DB", "0")))
r.set('foo', 'Redis connected successfully')
print(r.get('foo').decode())
r.delete("foo")
