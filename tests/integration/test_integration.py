import unittest
from app.todo import add_todo, get_todos

class TestIntegration(unittest.TestCase):
    def setUp(self):
        from app.todo import todos
        todos.clear()

    def test_add_and_get(self):
        add_todo("task_integration")
        self.assertIn("task_integration", get_todos())

if __name__ == "__main__":
    unittest.main()

