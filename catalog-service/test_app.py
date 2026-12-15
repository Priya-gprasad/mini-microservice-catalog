import unittest
from app import app

class CatalogServiceTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health(self):
        self.assertEqual(self.client.get("/health").status_code, 200)

    def test_products(self):
        response = self.client.get("/products")
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.get_json()), 1)

    def test_missing_product(self):
        self.assertEqual(self.client.get("/products/999").status_code, 404)

if __name__ == "__main__":
    unittest.main()
