class Memory:
    def __init__(self):
        self.history = []

    def add_user_message(self, msg):
        self.history.append(f"User: {msg}")

    def add_bot_message(self, msg):
        self.history.append(f"Bot: {msg}")

    def get_context(self):
        return " ".join(self.history[-6:])
