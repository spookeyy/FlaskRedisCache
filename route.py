from flask import jsonify, request
from flask import current_app as app
from flask_caching import Cache
from extensions import cache


items = []

# Mock function to simulate data retrieval
def get_items_from_mock_db():
    # Simulate a delay to mimic a database query
    import time
    time.sleep(2)
    return items

def register_routes(app):
    @app.route('/')
    def index():
        return 'Hello, World!'

    # add item to list
    @app.route('/add-item', methods=['POST'])
    def add_item():
        item = request.json.get('item')
        items.append(item)
        return jsonify({
            'items': items,
            'message': 'Item added successfully'
            })

    @app.route('/items', methods=['GET'])
    @cache.cached(timeout=60, key_prefix='items')
    def get_items():
        # Call the mock function to retrieve items
        cached_items = cache.get('items')
        if cached_items:
            return jsonify({'cached items': cached_items, 'message': 'Items retrieved from cache'})
        # items = get_items_from_mock_db()
        
        # If not cached, fetch from DB
        items_from_db = get_items_from_mock_db()
        cache.set('items', items_from_db, timeout=60)

        return jsonify({
            'items': items_from_db,
            'message': 'Items retrieved from DB and cached'
        })


    @app.route('/itemss', methods=['GET'])
    @cache.cached(timeout=60, key_prefix='items')
    def get_items2():
        # cached_response = redis_client.get('items')
        # if cached_response:
        #     return jsonify(cached_response)
        
        
        # # serialize the items to json
        # serialized_items = [item.to_dict() for item in items]

        # response = jsonify(serialized_items)
        # redis_client.set('items', response.get_data())
        response = jsonify(get_items_from_mock_db())
        return response

    @app.route('/clear-cache', methods=['GET'])
    def clear_cache():
        cache.delete('items')
        deleted = cache.get('items')
        if deleted:
            return jsonify({'deleted items in cache: ': deleted, 'message': 'Cache cleared successfully'})
        else:
            return jsonify({'message': 'Cache cleared successfully'})