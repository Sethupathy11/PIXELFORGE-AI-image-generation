import os, uuid, base64, sqlite3, requests
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")
UPLOAD_DIR = ROOT / "uploads"
GENERATED_DIR = ROOT / "generated"
DB_PATH = ROOT / "database" / "pixelforge.db"
for folder in (UPLOAD_DIR, GENERATED_DIR, DB_PATH.parent):
    folder.mkdir(parents=True, exist_ok=True)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 12 * 1024 * 1024
ALLOWED = {"png", "jpg", "jpeg", "webp"}
CF_GENERATE_MODEL = os.getenv("CLOUDFLARE_MODEL", "@cf/black-forest-labs/flux-1-schnell")
CF_EDIT_MODEL = os.getenv("CLOUDFLARE_EDIT_MODEL", "@cf/black-forest-labs/flux-2-klein-4b")
CF_TIMEOUT = 180

def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS images (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            prompt TEXT,
            operation TEXT NOT NULL,
            created_at TEXT NOT NULL
        )""")

def cloudflare_credentials():
    account = os.getenv("CLOUDFLARE_ACCOUNT_ID", "").strip()
    token = os.getenv("CLOUDFLARE_API_TOKEN", "").strip()
    if not account or not token:
        raise RuntimeError("Cloudflare credentials missing. Add Account ID and API Token in .env, then restart app.py.")
    return account, token

def cloudflare_url(model):
    account, _ = cloudflare_credentials()
    return f"https://api.cloudflare.com/client/v4/accounts/{account}/ai/run/{model}"

def save_image_bytes(raw, prompt, operation, extension=".jpg"):
    filename = f"{uuid.uuid4().hex}{extension}"
    (GENERATED_DIR / filename).write_bytes(raw)
    with db() as con:
        con.execute(
            "INSERT INTO images(filename,prompt,operation,created_at) VALUES(?,?,?,?)",
            (filename, prompt, operation, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        )
    return filename

def parse_cf_response(response):
    try:
        payload = response.json()
    except Exception:
        raise RuntimeError(f"Cloudflare returned HTTP {response.status_code} with an unreadable response.")
    if not response.ok or payload.get("success") is False:
        errors = payload.get("errors") or payload.get("messages") or payload
        raise RuntimeError(f"Cloudflare API error (HTTP {response.status_code}): {errors}")
    result = payload.get("result") or {}
    image_b64 = result.get("image")
    if not image_b64:
        raise RuntimeError("Cloudflare response did not contain an image. Check the selected model and its API schema.")
    try:
        return base64.b64decode(image_b64)
    except Exception:
        raise RuntimeError("Cloudflare returned image data that could not be decoded.")

def cf_generate(prompt, steps=4):
    _, token = cloudflare_credentials()
    response = requests.post(
        cloudflare_url(CF_GENERATE_MODEL),
        headers={"Authorization": f"Bearer {token}"},
        json={"prompt": prompt, "steps": max(4, min(int(steps), 8))},
        timeout=CF_TIMEOUT
    )
    return parse_cf_response(response)

def cf_edit(prompt, image_file):
    _, token = cloudflare_credentials()
    image_file.stream.seek(0)
    image_bytes = image_file.read()
    if not image_bytes:
        raise ValueError("The uploaded image is empty.")
    mime = image_file.mimetype or "image/png"
    # FLUX.2 Klein 4B accepts multipart form data and input_image_0.
    response = requests.post(
        cloudflare_url(CF_EDIT_MODEL),
        headers={"Authorization": f"Bearer {token}"},
        data={"prompt": prompt, "width": "1024", "height": "1024"},
        files={"input_image_0": (secure_filename(image_file.filename or "input.png"), image_bytes, mime)},
        timeout=CF_TIMEOUT
    )
    return parse_cf_response(response)

def store_upload(file):
    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
    if ext not in ALLOWED:
        raise ValueError("Unsupported file type. Use PNG, JPG or WEBP.")
    name = f"{uuid.uuid4().hex}_{secure_filename(file.filename)}"
    path = UPLOAD_DIR / name
    file.save(path)
    return path

@app.route("/")
def index():
    with db() as con:
        recent = con.execute("SELECT * FROM images ORDER BY id DESC LIMIT 8").fetchall()
    configured = bool(os.getenv("CLOUDFLARE_ACCOUNT_ID") and os.getenv("CLOUDFLARE_API_TOKEN"))
    return render_template("index.html", recent=recent, fal_ready=configured)

@app.route("/api/generate", methods=["POST"])
def generate():
    try:
        data = request.get_json(force=True)
        prompt = (data.get("prompt") or "").strip()
        if not prompt:
            return jsonify(error="Enter an image prompt first."), 400
        if len(prompt) > 2048:
            return jsonify(error="Prompt must be 2048 characters or fewer."), 400
        style = (data.get("style") or "none").strip()
        suffix = {
            "photorealistic": "photorealistic, professional photography, natural lighting, highly detailed",
            "cinematic": "cinematic composition, dramatic lighting, film still, rich atmosphere",
            "anime": "high quality anime illustration, expressive details, vibrant colors",
            "3d": "premium 3D render, global illumination, detailed materials",
            "watercolor": "watercolor painting, textured paper, delicate brush strokes",
            "fantasy": "epic fantasy concept art, intricate details, atmospheric lighting",
            "none": ""
        }.get(style, "")
        final_prompt = f"{prompt}, {suffix}" if suffix else prompt
        raw = cf_generate(final_prompt, data.get("steps", 4))
        filename = save_image_bytes(raw, final_prompt, "Text to Image")
        return jsonify(ok=True, filename=filename, prompt=final_prompt)
    except Exception as e:
        return jsonify(error=str(e)), 500

@app.route("/api/edit", methods=["POST"])
def edit():
    try:
        prompt = (request.form.get("prompt") or "").strip()
        image = request.files.get("image")
        if not image or not prompt:
            return jsonify(error="Upload an image and enter an editing instruction."), 400
        if len(prompt) > 2048:
            return jsonify(error="Prompt must be 2048 characters or fewer."), 400
        raw = cf_edit(prompt, image)
        filename = save_image_bytes(raw, prompt, "Image to Image")
        return jsonify(ok=True, filename=filename)
    except Exception as e:
        return jsonify(error=str(e)), 500

@app.route("/api/inpaint", methods=["POST"])
def inpaint():
    return jsonify(error="Precise mask-based inpainting is not enabled in this Cloudflare build. Use AI Image Editor for prompt-based image changes."), 501

@app.route("/api/remove-background", methods=["POST"])
def remove_background():
    return jsonify(error="Background removal needs a separate supported Cloudflare model/API. It is not enabled in this build."), 501

@app.route("/api/upscale", methods=["POST"])
def upscale():
    return jsonify(error="AI upscaling needs a separate supported Cloudflare model/API. It is not enabled in this build."), 501

@app.route("/api/enhance-prompt", methods=["POST"])
def enhance_prompt():
    data = request.get_json(force=True)
    prompt = (data.get("prompt") or "").strip()
    if not prompt:
        return jsonify(error="Type a short idea first."), 400
    enhanced = (prompt.rstrip(".") +
        ", beautifully composed, highly detailed, balanced lighting, "
        "professional quality, crisp focus, rich textures, coherent scene")
    return jsonify(prompt=enhanced)

@app.route("/api/gallery")
def gallery():
    with db() as con:
        rows = con.execute("SELECT * FROM images ORDER BY id DESC").fetchall()
    return jsonify(items=[dict(r) for r in rows])

@app.route("/generated/<path:filename>")
def generated(filename):
    return send_from_directory(GENERATED_DIR, filename)

@app.route("/health")
def health():
    return jsonify(ok=True, cloudflare_configured=bool(os.getenv("CLOUDFLARE_ACCOUNT_ID") and os.getenv("CLOUDFLARE_API_TOKEN")))

init_db()
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
