from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "name": "Render MCP Demo",
        "tools": [
            {
                "name": "ping",
                "description": "Responds with pong",
                "parameters": {}
            },
            {
                "name": "echo",
                "description": "Echo back input text",
                "parameters": {
                    "text": {"type": "string", "description": "Text to echo back"}
                }
            }
        ]
    })

@app.route("/ping", methods=["POST"])
def ping():
    return jsonify({"result": "pong"})

@app.route("/echo", methods=["POST"])
def echo():
    data = request.get_json()
    return jsonify({"result": data.get("text", "")})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
