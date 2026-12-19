import os
from flask import Flask, request, jsonify, render_template
from groq import Groq

app = Flask(__name__)

# کلید API از متغیر محیطی خونده می‌شه (تو Render تنظیم می‌کنی)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# حافظه‌ی ساده‌ی مکالمه (برای هر کاربر جدا نیست، فعلا ساده و سراسریه)
conversation_history = []

SYSTEM_PROMPT = (
    "تو یک دستیار هوشمند صوتی به سبک جارویس (از فیلم آیرون‌من) هستی. "
    "خیلی مختصر، مفید و کمی باکلاس جواب بده. جواب‌ها باید کوتاه باشن "
    "چون قراره با صدا خونده بشن."
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    global conversation_history

    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "پیام خالیه"}), 400

    conversation_history.append({"role": "user", "content": user_message})

    try:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}] + conversation_history[-20:]

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            max_tokens=300,
            messages=messages,
        )
        reply_text = response.choices[0].message.content
        conversation_history.append({"role": "assistant", "content": reply_text})

        return jsonify({"reply": reply_text})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/reset", methods=["POST"])
def reset():
    global conversation_history
    conversation_history = []
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
