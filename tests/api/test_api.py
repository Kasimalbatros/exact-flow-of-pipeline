import unittest
from app.main import app
import json

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_post_and_get_todos(self):
        response = self.client.post('/todos', json={'item': 'task_api'})
        self.assertEqual(response.status_code, 201)
        response = self.client.get('/todos')
        data = json.loads(response.data)
        self.assertIn('task_api', data)

if __name__ == "__main__":
    unittest.main()

