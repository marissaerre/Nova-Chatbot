import unittest
from chatbot import Chatbot


class TestChatbot(unittest.TestCase):

    def setUp(self):
        self.bot = Chatbot()

    def test_greeting(self):
        response = self.bot.get_response("hello")
        self.assertIn(response, ["Hello!", "Hey there!", "Hi!"])

    def test_name_memory(self):
        self.bot.get_response("My name is Marissa")
        self.assertEqual(
            self.bot.get_response("What is my name?"),
            "Your name is Marissa."
        )

    def test_unknown_name(self):
        self.assertEqual(
            self.bot.get_response("What is my name?"),
            "You haven't told me your name yet."
        )

    def test_empty_input(self):
        self.assertEqual(
            self.bot.get_response(""),
            "Please enter a message."
        )

    def test_unknown_input(self):
        self.assertEqual(
            self.bot.get_response("xyz123"),
            "I'm still learning. Could you rephrase that?"
        )


if __name__ == "__main__":
    unittest.main()