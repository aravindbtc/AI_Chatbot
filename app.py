from flask import Flask, render_template, request, jsonify
import requests
import json

app = Flask(__name__)

conversation_history = []


def generate_response(message):
    global conversation_history

    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "gemma2:9b",
            "messages": conversation_history + [{"role": "user", "content": message}],
            "stream": True
        },
        stream=True
    )

    final_text = ""

    for line in response.iter_lines():
        if line:
            json_line = json.loads(line.decode("utf-8"))
            if "message" in json_line:
                final_text += json_line["message"]["content"]

    conversation_history.append({"role": "assistant", "content": final_text})
    return final_text


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "")
    conversation_history.append({"role": "user", "content": user_msg})

    bot_reply = generate_response(user_msg)
    return jsonify({"response": bot_reply})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
