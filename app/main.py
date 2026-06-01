from flask import Flask, request, jsonify
from .processor import process_data

app = Flask(__name__)

@app.post('/process')
def process_endpoint():
    payload = request.get_json(force=True)
    result = process_data(payload)
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
