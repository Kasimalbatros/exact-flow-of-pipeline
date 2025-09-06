from flask import Flask, jsonify, request
from app.todo import add_todo, get_todos

app = Flask(__name__)

@app.route('/todos', methods=['GET'])
def list_todos():
    return jsonify(get_todos())

@app.route('/todos', methods=['POST'])
def create_todo():
    data = request.json
    item = data.get('item')
    add_todo(item)
    return jsonify({'item': item}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)

