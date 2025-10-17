
from flask import Flask, request, jsonify, send_from_directory
from main import evaluate_expression
import os


app = Flask(__name__, static_folder=None)
@app.route('/')
def serve_index():
	# Servir index.html desde el directorio actual
	return send_from_directory(os.path.dirname(os.path.abspath(__file__)), 'index.html')

@app.route('/run', methods=['POST'])
def run_minilang():
	data = request.get_json()
	code = data.get('code', '')
	try:
		result = evaluate_expression(code)
		return jsonify({'result': result})
	except Exception as e:
		return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
	app.run(debug=True)

