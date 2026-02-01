from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/play", methods=["POST"])
def play():
    global user_score, computer_score

    user_choice = request.json["choice"]
    computer_choice = random.choice(choices)

    result = ""

    if user_choice == computer_choice:
        result = "Tie"
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "scissors" and computer_choice == "paper") or
        (user_choice == "paper" and computer_choice == "rock")
    ):
        result = "You Win 🎉"
        user_score += 1
    else:
        result = "You Lose 😢"
        computer_score += 1

    return jsonify({
        "user": user_choice,
        "computer": computer_choice,
        "result": result,
        "user_score": user_score,
        "computer_score": computer_score
    })

if __name__ == "__main__":
    app.run(debug=True)
