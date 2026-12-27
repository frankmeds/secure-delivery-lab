# ABOUTME: Tests through the HTTP layer, including an SQL injection attempt.
# ABOUTME: Run from app/: python -m unittest
import unittest

from main import app


class OwnerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.client = app.test_client()

    def test_known_service(self) -> None:
        response = self.client.get("/owner", query_string={"service": "payments"})
        self.assertEqual((response.status_code, response.json), (200, {"owner": "team-a"}))

    def test_unknown_service(self) -> None:
        self.assertEqual(self.client.get("/owner", query_string={"service": "x"}).status_code, 404)

    def test_injection_finds_nothing(self) -> None:
        response = self.client.get("/owner", query_string={"service": "x' OR '1'='1"})
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
