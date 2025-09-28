
from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory user storage: {user_id: user_data}
users = {}

# GET all users or by user_id
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    if user_id in users:
        return jsonify({user_id: users[user_id]}), 200
    return jsonify({'error': 'User not found'}), 404

# POST: Add new user (expects JSON { "name": "username", ... })
@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    user_id = str(len(users) + 1)
    users[user_id] = data
    return jsonify({'user_id': user_id, 'user': data}), 201

# PUT: Update existing user info
@app.route('/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id in users:
        users[user_id].update(request.json)
        return jsonify({user_id: users[user_id]}), 200
    return jsonify({'error': 'User not found'}), 404

# DELETE: Delete a user
@app.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id in users:
        deleted = users.pop(user_id)
        return jsonify({'deleted': {user_id: deleted}}), 200
    return jsonify({'error': 'User not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)