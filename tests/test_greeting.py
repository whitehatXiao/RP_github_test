import unittest
from src.greeting import say_hello, say_goodbye


class TestGreeting(unittest.TestCase):
    """测试问候语功能"""
    
    def test_say_hello_default(self):
        """测试默认问候语"""
        result = say_hello()
        self.assertEqual(result, "Hello, World!")
    
    def test_say_hello_with_name(self):
        """测试带名字的问候语"""
        result = say_hello("Alice")
        self.assertEqual(result, "Hello, Alice!")
    
    def test_say_goodbye_default(self):
        """测试默认告别语"""
        result = say_goodbye()
        self.assertEqual(result, "Goodbye, World!")
    
    def test_say_goodbye_with_name(self):
        """测试带名字的告别语"""
        result = say_goodbye("Bob")
        self.assertEqual(result, "Goodbye, Bob!")


if __name__ == "__main__":
    unittest.main()
