from flask import Flask, jsonify, request, render_template
import requests
import os

app = Flask(__name__)

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
DEFAULT_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/api/status")
def status():
    try:
        response = requests.get(f"{OLLAMA_URL}/api/tags", timeout=3)
        response.raise_for_status()
        models = [m.get("name", "") for m in response.json().get("models", [])]
        return jsonify({"connected": True, "models": models, "default_model": DEFAULT_MODEL})
    except requests.RequestException:
        return jsonify({
            "connected": False,
            "models": [],
            "default_model": DEFAULT_MODEL,
            "message": "Ollama дастрас нест. Санҷед, ки Ollama фаъол аст."
        }), 503

@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    model = (data.get("model") or DEFAULT_MODEL).strip()
    history = data.get("history") or []

    if not message:
        return jsonify({"error": "Паём холӣ аст."}), 400

    messages = [{
        "role": "system",
        "content": (
            "You are RavonAI, a helpful, honest and clear AI assistant. "
            "Support Tajik, Russian and English. Reply in the language used by the user. "
            "For Tajik, use natural, understandable Tajik Cyrillic. "
            "If unsure, say so. Do not invent facts."
        )
    }]

    for item in history[-12:]:
        role = item.get("role")
        content = item.get("content")
        if role in ("user", "assistant") and isinstance(content, str):
            messages.append({"role": role, "content": content[:6000]})
    messages.append({"role": "user", "content": message})

    try:
        response = requests.post(
    f"{OLLAMA_URL}/api/chat",
    json={
        "model": model,
        "messages": messages,
        "think": False,
        "stream": False,
        "keep_alive": "10m"
    },
    timeout=300
)
        response.raise_for_status()
        answer = response.json().get("message", {}).get("content", "")
        return jsonify({"answer": answer, "model": model})
    except requests.Timeout:
        return jsonify({"error": "Ҷавоб дер шуд. Бори дигар кӯшиш кунед."}), 504
    except requests.RequestException as exc:
        return jsonify({
            "error": "Ба Ollama пайваст шуда натавонистем. Фаъол будани Ollama ва насб шудани моделро санҷед.",
            "details": str(exc)
        }), 502

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
