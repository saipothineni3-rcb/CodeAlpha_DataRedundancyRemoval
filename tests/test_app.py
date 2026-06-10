import os
import tempfile
import unittest

from app import create_app


class DataRedundancyTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.temp_dir.name, "test.db")
        self.app = create_app(db_path=self.db_path)
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_validation_rejects_bad_inputs(self):
        response = self.client.post(
            "/",
            data={
                "name": "!invalid",
                "email": "not-an-email",
                "phone": "123",
                "description": "Too short",
            },
            follow_redirects=True,
        )
        self.assertIn(b"Please correct", response.data)

    def test_duplicate_email_is_rejected(self):
        self.client.post(
            "/",
            data={
                "name": "Alice Johnson",
                "email": "alice@example.com",
                "phone": "555-1234",
                "description": "First accepted record for duplicate testing.",
            },
        )
        response = self.client.post(
            "/",
            data={
                "name": "Alice Johnson",
                "email": "alice@example.com",
                "phone": "555-9999",
                "description": "This submission should be flagged as a duplicate.",
            },
        )
        self.assertIn(b"Duplicate", response.data)

    def test_possible_match_is_flagged(self):
        self.client.post(
            "/",
            data={
                "name": "Samuel Lee",
                "email": "sam@example.com",
                "phone": "555-0101",
                "description": "Cloud infrastructure support specialist for regional clients.",
            },
        )
        response = self.client.post(
            "/",
            data={
                "name": "Sam Lee",
                "email": "sam2@example.com",
                "phone": "555-0102",
                "description": "Cloud infrastructure support specialist for regional customers.",
            },
        )
        self.assertIn(b"Possible match", response.data)


if __name__ == "__main__":
    unittest.main()
