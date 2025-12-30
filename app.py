from flask import Flask, render_template, request, redirect, url_for
from models import User, Event
import random

app = Flask(__name__)

user = User("P1", balance=500)

events = [
    Event("Dice Roll", odds = 6, win_probability = 1/6),
    Event("Coin Toss", odds = 2, win_probability = 1/2)
]

@app.route("/", methods=["GET", "POST"])
def index():
    message = None
    result = None

    if request.method == "POST":
        event_name = request.form["event"]
        try:
            bet_amount = int(request.form["bet_amount"])
        except (ValueError, TypeError):
            message = "Enter valid number for bet"
            return render_template("index.html", user=user, events=events, message=message)

        selected_event = None

        for e in events:
            if e.name == event_name:
                selected_event = e
                break

        if selected_event is None:
            message = "Event not available/existing."
            return render_template("index.html", user=user, events=events, message=message)

        outcome = user.bet(bet_amount, selected_event)
        message = outcome["message"]
        result = outcome["result"]

    return render_template("index.html", user=user, events=events, message=message, result=result)



@app.route("/history")
def history():
    return render_template("history.html", user=user)

if __name__ == "__main__":
    app.run(debug=True)
