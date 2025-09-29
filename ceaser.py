from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

def caesar_cipher_encrypt(text, shift): #function prototype
    result = ""
    for char in text:  # Check if the character is a letter (A-Z or a-z)
        if char.isalpha():
            shift_base = ord('A') if char.isupper() else ord('a')# If it's uppercase, use 'A' (65), otherwise use 'a' (97)
            shifted_char = chr((ord(char) - shift_base + shift) % 26 + shift_base) # Shift the letter using Caesar Cipher logic
            result += shifted_char # Add the encrypted character to the result
        else:   
            result += char # If it's not a letter (e.g., space or punctuation), add it unchanged
    return result # Return the final encrypted message

def caesar_cipher_decrypt(text, shift): #Function to decrypt the message (just reverse the shift)
    return caesar_cipher_encrypt(text, -shift) #Decryption is the same as encryption, but with a negative shift

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/process', methods=['POST'])
def process_cipher():
    try:
        data = request.get_json()
        message = data.get('message', '')
        shift = data.get('shift', 0)
        operation = data.get('operation', 'encrypt')
        
        if not message:
            return jsonify({'success': False, 'error': 'Message cannot be empty'})
        
        if operation == 'encrypt':
            result = caesar_cipher_encrypt(message, shift)
        elif operation == 'decrypt':
            result = caesar_cipher_decrypt(message, shift)
        else:
            return jsonify({'success': False, 'error': 'Invalid operation'})
        
        return jsonify({'success': True, 'result': result})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)