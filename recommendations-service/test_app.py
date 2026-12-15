import unittest
from unittest.mock import patch, Mock
from app import app

class RecommendationServiceTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health(self):
        self.assertEqual(self.client.get("/health").status_code, 200)

    @patch("app.requests.get")
    def test_recommendations_calls_other_services(self, mock_get):
        user_response = Mock()
        user_response.json.return_value = {"id": 1, "name": "Aarav", "interests": ["Books"]}
        user_response.raise_for_status.return_value = None

        catalog_response = Mock()
        catalog_response.json.return_value = [
            {"id": 1, "name": "Python Programming", "category": "Books", "price": 499},
            {"id": 2, "name": "Wireless Mouse", "category": "Electronics", "price": 799}
        ]
        catalog_response.raise_for_status.return_value = None
        mock_get.side_effect = [user_response, catalog_response]

        response = self.client.get("/recommendations/1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.get_json()["recommendations"]), 1)
        self.assertEqual(mock_get.call_count, 2)

if __name__ == "__main__":
    unittest.main()
