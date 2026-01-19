from flask import Flask, render_template, request, jsonify, session, redirect
from chatbot import chatbot_response

app = Flask(__name__)
app.secret_key = "vce_secret_key"   # required for session

# ---------------- LOGIN PAGE ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    data = request.get_json()
    roll = data.get("roll")

    # simple validation (customize later)
    if roll and len(roll) >= 8:
        session["student"] = roll
        return jsonify({"success": True})
    else:
        return jsonify({"success": False})


# ---------------- CHATBOT PAGE ----------------
@app.route("/")
def home():
    if "student" not in session:
        return redirect("/login")
    return render_template("index.html")


# ---------------- CHAT API ----------------
@app.route("/chat", methods=["POST"])
def chat():
    if "student" not in session:
        return jsonify({"reply": "Please login first"})

    data = request.get_json()
    user_message = data["message"]
    reply = chatbot_response(user_message)
    return jsonify({"reply": reply})


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
