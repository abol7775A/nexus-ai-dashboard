
from flask import Flask, render_template, jsonify

app = Flask(__name__)

tasks = [
    {"name": "Design dashboard", "done": True},
    {"name": "Build Python backend", "done": False},
    {"name": "Create AI interface", "done": False}
]

@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)

@app.route("/api/stats")
def stats():
    return jsonify({
        "projects": 12,
        "tasks": len(tasks),
        "completed": sum(1 for task in tasks if task["done"]),
        "status": "online"
    })

if __name__ == "__main__":
    app.run(debug=True)
