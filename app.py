import os
import uuid
import logging
from threading import Lock

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from google import genai
from google.genai import types

load_dotenv()

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
if MODEL_NAME in {"gemini-2.5-flash", "gemini-2.5-flash-lite"}:
    MODEL_NAME = "gemini-3.5-flash-lite"
MAX_HISTORY_MESSAGES = int(os.getenv("MAX_HISTORY_MESSAGES", "10"))

SYSTEM_INSTRUCTION = """
You are Kryptix AI, a helpful, friendly, and practical AI assistant.
Give clear, accurate answers in easy-to-understand language.
Use numbered steps for instructions and short examples when useful.
If you are unsure about something, say so rather than inventing facts.
Keep the conversation context in mind and refer to earlier messages when relevant.
"""

# In-memory conversation store: each ID has its own list of role/text messages.
# This is suitable for a small internship demo. A production app should use a database.
conversations = {}
conversations_lock = Lock()

client = genai.Client(
    api_key=API_KEY,
    http_options=types.HttpOptions(timeout=30000)
) if API_KEY else None


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "api_configured": client is not None,
        "model": MODEL_NAME
    })


@app.post("/api/chat")
def chat():
    if client is None:
        return jsonify({
            "error": "Gemini API key is missing. Add GEMINI_API_KEY to your .env file and restart the app."
        }), 503

    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    conversation_id = str(data.get("conversation_id") or uuid.uuid4())

    if not message:
        return jsonify({"error": "Please enter a message."}), 400
    if len(message) > 4000:
        return jsonify({"error": "Message is too long. Please keep it under 4,000 characters."}), 400

    with conversations_lock:
        history = conversations.setdefault(conversation_id, [])
        # Keep only the most recent N messages (user + assistant messages).
        recent_history = history[-MAX_HISTORY_MESSAGES:]
        # Copy the list so the API call does not mutate shared state.
        contents = [
            {"role": item["role"], "parts": [{"text": item["text"]}]}
            for item in recent_history
        ]
        contents.append({"role": "user", "parts": [{"text": message}]})

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.7,
                max_output_tokens=800
            )
        )
        answer = (response.text or "").strip()
        if not answer:
            raise RuntimeError("The AI returned an empty response.")

        with conversations_lock:
            current = conversations.setdefault(conversation_id, [])
            current.extend([
                {"role": "user", "text": message},
                {"role": "model", "text": answer}
            ])
            # Bound stored memory too, rather than allowing it to grow forever.
            conversations[conversation_id] = current[-MAX_HISTORY_MESSAGES:]

        return jsonify({
            "conversation_id": conversation_id,
            "reply": answer,
            "history_messages_kept": min(len(conversations[conversation_id]), MAX_HISTORY_MESSAGES)
        })

    except Exception as exc:
        logger.exception("Gemini API request failed")
        # Do not expose API keys or raw provider internals to the browser.
        return jsonify({
            "error": "Kryptix AI could not reach the AI service. Please try again in a moment. "
                     "If the problem continues, check your API key, quota, and internet connection."
        }), 502


@app.post("/api/reset")
def reset_conversation():
    data = request.get_json(silent=True) or {}
    conversation_id = str(data.get("conversation_id", ""))
    if conversation_id:
        with conversations_lock:
            conversations.pop(conversation_id, None)
    return jsonify({"status": "reset"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "5000")), debug=False)
