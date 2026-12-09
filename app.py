"""GET /jobs?city=Pune&q=analyst[&fresher_only=false] -> JSON, newest first."""
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()

@app.get("/")
def index():
    return jsonify(service="job-feed", try_it="/jobs?city=Pune&q=analyst")

@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
    result = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"),
                    fresher_only=fresher_only)
    return jsonify(count=len(result), jobs=result)

if __name__ == "__main__":
    app.run(debug=True)
