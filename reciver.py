from flask import Flask, request, jsonify
import json
app = Flask(__name__)

@app.route('/data', methods=['POST'])  # Set the method to POST
def save_data():
    data = request.json 
    print(data)
    with open('keys.json', 'w') as f:
        json.dump(data, f)
    return jsonify({"status": "saved"}), 200 

if __name__ == "__main__":
    app.run("0.0.0.0", port=5000)
