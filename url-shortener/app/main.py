### app/main.py
from flask import Flask, request, jsonify, redirect
from app.models import url_store
from app.utils import generate_short_code, is_valid_url
import time

app = Flask(__name__)

@app.route('/')
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "URL Shortener API"
    })

@app.route('/api/health')
def api_health():
    return jsonify({
        "status": "ok",
        "message": "URL Shortener API is running"
    })

@app.route("/api/shorten", methods=["POST"])
def shorten_url():
    data = request.get_json()
    original_url = data.get("url")

    if not is_valid_url(original_url):
        return jsonify({"error": "Invalid URL"}), 400

    short_code = generate_short_code()
    while short_code in url_store:
        short_code = generate_short_code()

    url_store[short_code] = {
        "url": original_url,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "clicks": 0
    }

    return jsonify({
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    }), 201

@app.route("/<short_code>", methods=["GET"])
def redirect_to_original(short_code):
    data = url_store.get(short_code)
    if not data:
        return jsonify({"error": "Short URL not found"}), 404

    data["clicks"] += 1
    return redirect(data["url"])

@app.route("/api/stats/<short_code>", methods=["GET"])
def get_stats(short_code):
    data = url_store.get(short_code)
    if not data:
        return jsonify({"error": "Short code not found"}), 404

    return jsonify({
        "url": data["url"],
        "clicks": data["clicks"],
        "created_at": data["created_at"]
    }), 200
