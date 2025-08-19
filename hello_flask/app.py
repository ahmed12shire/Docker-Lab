from flask import Flask
import redis
import os



app = Flask(__name__)


# connect to Redis (use service name `my-db` from docker-compose)
r = redis.Redis(host="redis", port=6379, decode_responses=True)

@app.route('/')
def welcome():
    return 'HWelcome to the app!'


@app.route("/count")
def count():
    visits = r.incr("visits")  # atomic increment
    return f"Visit count: {visits}\n"

if  __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)