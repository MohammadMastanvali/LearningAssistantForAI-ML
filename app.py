import os
from flask import Flask, render_template, request, jsonify, send_from_directory
from dotenv import load_dotenv

# Utils
from utils.groq_utils import generate_content
from utils.audio_utils import text_to_audio
from utils.code_executor import detect_dependencies
from utils.image_utils import generate_image

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Secret key (safe default)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key")

# =========================
# PAGE ROUTES
# =========================

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/text")
def text_page():
    return render_template("text_explanation.html")


@app.route("/code")
def code_page():
    return render_template("code_generation.html")


@app.route("/audio")
def audio_page():
    return render_template("audio_learning.html")


@app.route("/image")
def image_page():
    return render_template("image_visualization.html")


# =========================
# API ROUTES
# =========================

@app.route("/api/generate-text", methods=["POST"])
def generate_text_api():
    data = request.get_json()
    topic = data.get("topic", "")
    length = data.get("length", "brief")

    content = generate_content(topic, length, "text")

    return jsonify({
        "content": content
    })


@app.route("/api/generate-code", methods=["POST"])
def generate_code_api():
    data = request.get_json()
    topic = data.get("topic", "")

    code = generate_content(topic, "brief", "code")

    # Safely detect dependencies (ignore malformed outputs)
    try:
        dependencies = detect_dependencies(code)
    except Exception:
        dependencies = []

    return jsonify({
        "code": code,
        "dependencies": dependencies
    })


@app.route("/api/generate-audio", methods=["POST"])
def generate_audio_api():
    data = request.get_json()
    topic = data.get("topic", "")

    script = generate_content(topic, "brief", "audio")
    filename = text_to_audio(script)

    return jsonify({
        "script": script,
        "audio_url": f"/audio/{filename}"
    })


@app.route("/api/generate-image", methods=["POST"])
def generate_image_api():
    data = request.get_json()
    topic = data.get("topic", "")

    # Generate prompt using LLM (text-based)
    prompt = generate_content(topic, "brief", "image_prompt")

    # Automatically generate image locally
    filename = generate_image(prompt)

    return jsonify({
        "prompt": prompt,
        "image_url": f"/generated-image/{filename}"
    })


# =========================
# STATIC FILE SERVING
# =========================

@app.route("/audio/<filename>")
def serve_audio(filename):
    return send_from_directory("generated_audio", filename)


@app.route("/generated-image/<filename>")
def serve_image(filename):
    return send_from_directory("generated_images", filename)


# =========================
# RUN SERVER
# =========================

if __name__ == "__main__":
    app.run(debug=True)
