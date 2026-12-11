from flask import Flask, render_template, request, jsonify
from algorithms import run_search, run_all, run_scenarios

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/search")
def search():
    data = request.get_json(force=True)
    try:
        result = run_search(
            algorithm=data.get("algorithm", "astar"),
            grid=data["grid"],
            start=data["start"],
            goal=data["goal"],
            diagonal=bool(data.get("diagonal", False)),
            heuristic=data.get("heuristic", "manhattan"),
        )
        return jsonify(result)
    except (KeyError, ValueError, TypeError) as exc:
        return jsonify({"error": str(exc)}), 400

@app.post("/api/compare")
def compare():
    data = request.get_json(force=True)
    try:
        result = run_all(
            grid=data["grid"], start=data["start"], goal=data["goal"],
            diagonal=bool(data.get("diagonal", False)),
            heuristic=data.get("heuristic", "manhattan"),
        )
        return jsonify(result)
    except (KeyError, ValueError, TypeError) as exc:
        return jsonify({"error": str(exc)}), 400

@app.get("/api/tests")
def tests():
    return jsonify(run_scenarios())

if __name__ == "__main__":
    app.run(debug=True)
