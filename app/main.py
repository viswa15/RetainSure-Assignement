from flask import Flask, jsonify, request, redirect
from datetime import datetime, timezone
from .models import url_database, lock
from .utils import is_valid_url, generate_short_code

app = Flask(__name__)

# --- Health Check Endpoints ---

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

# --- URL Shortener Endpoints ---

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    """Endpoint to shorten a URL."""
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({"error": "URL is required"}), 400

    original_url = data['url']

    if not is_valid_url(original_url):
        return jsonify({"error": "Invalid URL provided"}), 400

    while True:
        short_code = generate_short_code()
        if short_code not in url_database:
            break
    
    with lock:
        url_database[short_code] = {
            'original_url': original_url,
            'clicks': 0,
            'created_at': datetime.now(timezone.utc).isoformat()
        }

    short_url = request.host_url + short_code
    return jsonify({
        "short_code": short_code,
        "short_url": short_url
    }), 201


@app.route('/<short_code>')
def handle_redirect(short_code):
    """Endpoint to handle redirection from a short code."""
    # This route should not match the 'api' prefix
    if short_code == 'api':
        return jsonify({"error": "Not found"}), 404

    url_mapping = url_database.get(short_code)

    if url_mapping:
        with lock:
            url_mapping_safe = url_database.get(short_code)
            if url_mapping_safe:
                 url_mapping_safe['clicks'] += 1
        return redirect(url_mapping['original_url'], code=301)
    else:
        return jsonify({"error": "Short code not found"}), 404


@app.route('/api/stats/<short_code>')
def get_stats(short_code):
    """Endpoint to get analytics for a short code."""
    url_mapping = url_database.get(short_code)

    if url_mapping:
        return jsonify({
            "url": url_mapping['original_url'],
            "clicks": url_mapping['clicks'],
            "created_at": url_mapping['created_at']
        }), 200
    else:
        return jsonify({"error": "Short code not found"}), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)