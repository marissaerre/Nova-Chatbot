import random
import re
from datetime import datetime


class Chatbot:

    def __init__(self):
        self.name = "Nova"
        self.user_name = None

        self.responses = {
            "hello": ["Hello!", "Hey there!", "Hi!"],
            "how are you": ["I'm great!", "Ready to help!"],
            "your name": ["My name is Nova."],
            "python": ["Python is a versatile programming language."],
            "java": ["Java is an object-oriented programming language."],
            "artificial intelligence": [
                "AI enables computers to perform tasks that typically require human intelligence."
            ],
            "help": ["Ask me about Python, Java, AI, or programming."],
            "thank you": ["You're welcome!", "Happy to help!"]
        }

    def get_response(self, message):
        message = message.strip()
        text = message.lower()

        if not text:
            return "Please enter a message."

        match = re.fullmatch(
            r"my name is ([a-zA-Z -]+)[.!]?",
            message,
            re.IGNORECASE
        )

        if match:
            self.user_name = match.group(1).strip().title()
            return f"Nice to meet you, {self.user_name}!"

        if "what is my name" in text:
            if self.user_name:
                return f"Your name is {self.user_name}."
            return "You haven't told me your name yet."

        if "time" == text or "what time is it" in text:
            return datetime.now().strftime("It is %I:%M %p.")

        if "date" == text or "what is today's date" in text:
            return datetime.now().strftime("Today is %B %d, %Y.")

        for keyword, answers in self.responses.items():
            if re.search(r"\b" + re.escape(keyword) + r"\b", text):
                response = random.choice(answers)

                if keyword == "hello" and self.user_name:
                    response += f" {self.user_name}!"

                return response

        return "I'm still learning. Could you rephrase that?"

    def save_history(self, message, response):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("chat_history.txt", "a", encoding="utf-8") as file:
            file.write(f"[{timestamp}]\n")
            file.write(f"User: {message}\n")
            file.write(f"Nova: {response}\n\n")

    def run(self):
        print("Welcome to Nova Chatbot!")
        print("Type 'exit' to end the conversation.")
        print("Messages are saved locally to chat_history.txt.")
        print("Avoid entering sensitive information.\n")

        while True:
            message = input("You: ")

            if message.lower().strip() == "exit":
                print("Nova: Goodbye!")
                break

            response = self.get_response(message)
            print(f"Nova: {response}")

            self.save_history(message, response)


if __name__ == "__main__":
    chatbot = Chatbot()
    chatbot.run()