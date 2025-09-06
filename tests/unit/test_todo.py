import unittest
from app.todo import add_todo, get_todos

class TestTodo(unittest.TestCase):
    def setUp(self):
        # clear list before each test
        from app.todo import todos
        todos.clear()

    def test_add_todo(self):
        result = add_todo("task1")
        self.assertEqual(result, "task1")
        self.assertEqual(get_todos(), ["task1"])

    def test_get_todos_empty(self):
        self.assertEqual(get_todos(), [])

if __name__ == "__main__":
    unittest.main()

