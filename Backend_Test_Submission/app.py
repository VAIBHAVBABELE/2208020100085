from flask import Flask, request, redirect, jsonify
import hashlib

app = Flask(__name__)


url_db = {}
hit_count = {}


@app.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    original_url = data.get("url")
    if not original_url:
        return jsonify({"error": "URL is required"}), 400
    
    
    short_key = hashlib.md5(original_url.encode()).hexdigest()[:6]
    url_db[short_key] = original_url
    hit_count[short_key] = 0
    
    short_url = f"http://localhost:5000/{short_key}"
    return jsonify({"short_url": short_url})


@app.route('/<short_key>', methods=['GET'])
def redirect_url(short_key):
    original_url = url_db.get(short_key)
    if not original_url:
        return jsonify({"error": "Invalid URL"}), 404
    
    
    hit_count[short_key] += 1
    return redirect(original_url)


@app.route('/stats/<short_key>', methods=['GET'])
def stats(short_key):
    if short_key not in hit_count:
        return jsonify({"error": "Invalid key"}), 404
    return jsonify({
        "url": url_db[short_key],
        "hits": hit_count[short_key]
    })

if __name__ == "__main__":
    app.run(debug=True)
