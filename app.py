from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "ok", "message": "Hello from gp1-demo!"})

def add_numbers(a, b):
    return a + b

@app.route("/add", methods=["POST"])
def add():
    data = request.get_json()
    a = data.get("a")
    b = data.get("b")
    return jsonify({"result": add_numbers(a, b)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)