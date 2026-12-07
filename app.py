
from flask import Flask, render_template, request, jsonify
import json
import urllib.request
import urllib.error

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:3b"

SYSTEM_PROMPT = """
You are SmartBot, a friendly and intelligent AI assistant.

You can answer general questions about:
- Education and programming
- Python, Java, C, SQL and HTML
- Technology and cloud computing
- Science and mathematics
- Career guidance and interview preparation
- General knowledge and everyday topics

Give clear, accurate and helpful answers.
Explain difficult concepts in simple language.
Use examples when useful.
Be polite and conversational.
If you do not know an answer, say so honestly.
"""

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(silent=True) or {}
        messages = data.get("messages", [])

        if not isinstance(messages, list) or not messages:
            return jsonify({"reply": "Please enter a message."}), 400

        # Keep only the latest conversation messages
        messages = messages[-12:]

        ollama_messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

        for message in messages:
            if not isinstance(message, dict):
                continue

            role = message.get("role")
            content = message.get("content")

            if role in ["user", "assistant"] and isinstance(content, str):
                ollama_messages.append({
                    "role": role,
                    "content": content[:4000]
                })

        if len(ollama_messages) == 1:
            return jsonify({"reply": "Please type a message."}), 400

        payload = {
            "model": MODEL,
            "messages": ollama_messages,
            "stream": False
        }

        body = json.dumps(payload).encode("utf-8")

        req = urllib.request.Request(
            OLLAMA_URL,
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urllib.request.urlopen(req, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        reply = result.get("message", {}).get("content", "")

        if not reply:
            reply = "Sorry, I couldn't generate a response. Please try again."

        return jsonify({"reply": reply})

    except urllib.error.URLError:
        return jsonify({
            "reply": "I cannot connect to Ollama. Please make sure Ollama is running on your computer."
        }), 503

    except Exception as error:
        print("Chatbot error:", error)
        return jsonify({
            "reply": "Something went wrong. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)

