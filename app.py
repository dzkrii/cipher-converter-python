from flask import Flask, render_template, request, jsonify
from cipher_logic import encrypt_combined, decrypt_combined

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/encrypt', methods=['POST'])
def encrypt():
    data = request.json
    text = data.get('text', '')
    caesar_key = int(data.get('caesar_key', 0))
    rail_key = int(data.get('rail_key', 1))
    affine_a = int(data.get('affine_a', 1))
    affine_b = int(data.get('affine_b', 0))
    
    try:
        result = encrypt_combined(text, caesar_key, rail_key, affine_a, affine_b)
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/decrypt', methods=['POST'])
def decrypt():
    data = request.json
    text = data.get('text', '')
    caesar_key = int(data.get('caesar_key', 0))
    rail_key = int(data.get('rail_key', 1))
    affine_a = int(data.get('affine_a', 1))
    affine_b = int(data.get('affine_b', 0))
    
    try:
        result = decrypt_combined(text, caesar_key, rail_key, affine_a, affine_b)
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

import os

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5001))
    app.run(host='0.0.0.0', port=port)
