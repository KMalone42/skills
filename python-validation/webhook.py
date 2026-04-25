#!/usr/bin/env python3
"""Webhook server for python-validation skill"""

from flask import Flask, request, jsonify
from src.main import validate_python_code

app = Flask(__name__)

@app.route('/validate', methods=['POST', 'GET'])
def validate():
    try:
        if request.method == 'POST':
            code = request.json.get('code', '')
        else:
            code = request.args.get('code', '')
        
        result = validate_python_code(code)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/validate-file', methods=['POST'])
def validate_file():
    try:
        file_path = request.json.get('file', '')
        with open(file_path, 'r') as f:
            code = f.read()
        
        result = validate_python_code(code)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Run on 0.0.0.0 for network access
    app.run(host='0.0.0.0', port=5000, debug=False)
