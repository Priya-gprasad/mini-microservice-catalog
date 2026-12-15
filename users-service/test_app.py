import unittest
from app import app

class UsersServiceTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health(self):
        self.assertEqual(self.client.get("/health").status_code, 200)

    def test_users(self):
        response = self.client.get("/users")
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.get_json()), 1)

    def test_missing_user(self):
        self.assertEqual(self.client.get("/users/999").status_code, 404)

if __name__ == "__main__":
    unittest.main()
