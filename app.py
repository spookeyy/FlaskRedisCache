# https://medium.com/@fahadnujaimalsaedi/using-flask-and-redis-to-optimize-web-application-performance-34a8ae750097
from flask import Flask
from extensions import cache
import redis

def create_app():
    application = Flask(__name__)

    application.config['CACHE_TYPE'] = 'redis'
    application.config['CACHE_REDIS_HOST'] = 'localhost'
    application.config['CACHE_REDIS_PORT'] = 6379
    application.config['CACHE_REDIS_DB'] = 0

    # Bind the single cache instance
    cache.init_app(application)

    # Init redis client (if you want direct Redis usage)
    redis_client = redis.Redis(
        host=application.config['CACHE_REDIS_HOST'], 
        port=application.config['CACHE_REDIS_PORT'], 
        db=application.config['CACHE_REDIS_DB']
    )

    return application

app = create_app()

# register routes AFTER cache is initialized
import route
route.register_routes(app)

if __name__ == '__main__':
    app.run(debug=True)
