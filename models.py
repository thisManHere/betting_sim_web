import random 

class User:
    def __init__(self, name, balance=500):
        self.name = name
        self.balance = balance
        self.history = []
    
    def bet(self, amount, event):
        if amount > self.balance:
            return {
                "result": "error",
                "message": "Insufficient balance."
            }

        outcome = event.play()
        result = outcome["result"]

        if result == "win":
            won = amount * event.odds
            self.balance = self.balance + won
        else:
            self.balance = self.balance - amount

        record = {
            "event": event.name,
            "bet_amount": amount,
            "result": result,
            "balance": self.balance
        }
        self.history.append(record)

        return {
            "result" : result,
            "message" : outcome["message"],
            "balance" : self.balance           
            }
        

class Event: 
    def __init__(self, name, odds, win_probability):
        self.name = name
        self.odds = odds
        self.win_probability = win_probability

    def play(self):
        if random.random() < self.win_probability:
            return {
                "result" : "win",
                "message": "Congratulations ! 🎉"
            }
        else: 
            return {
                "result" : "lose",
                "message" : "You have unfortunately lost"
            }