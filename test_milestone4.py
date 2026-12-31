"""
Milestone 4: Regression tests for the Flask RAG interface.

Tests input validation, security headers, citation extraction,
and API behavior without making Gemini API calls.
"""

import unittest
from unittest.mock import patch

from serve import app, supporting_sources


class TestMilestone4(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_homepage(self):
        """Milestone 4: The Web UI must load."""
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"The Unofficial Guide", response.data)

    def test_empty_question(self):
        """Milestone 4: Reject empty questions."""
        response = self.client.post(
            "/ask",
            json={"question": ""}
        )

        self.assertEqual(response.status_code, 400)

    def test_invalid_question_type(self):
        """Milestone 4: Reject non-string questions."""
        response = self.client.post(
            "/ask",
            json={"question": 123}
        )

        self.assertEqual(response.status_code, 400)

    def test_question_length(self):
        """Milestone 4: Enforce the 500-character limit."""
        response = self.client.post(
            "/ask",
            json={"question": "A" * 501}
        )

        self.assertEqual(response.status_code, 400)

    def test_supporting_sources(self):
        """Milestone 4: Distinguish cited and retrieved files."""
        answer = (
            "Trains run every 40 minutes "
            "(guide_marchwood.md)."
        )

        retrieved = [
            "guide_marchwood.md",
            "guide_eating.md",
        ]

        result = supporting_sources(answer, retrieved)

        self.assertEqual(
            result,
            ["guide_marchwood.md"]
        )

    def test_security_headers(self):
        """Milestone 4: Verify browser security headers."""
        response = self.client.get("/")

        self.assertEqual(
            response.headers.get("X-Content-Type-Options"),
            "nosniff"
        )

        self.assertEqual(
            response.headers.get("X-Frame-Options"),
            "DENY"
        )

        self.assertIn(
            "default-src 'self'",
            response.headers.get(
                "Content-Security-Policy", ""
            )
        )

    @patch("app.ask_pipeline")
    def test_grounded_response(self, mock_pipeline):
        """Milestone 4: Verify API source separation."""
        mock_pipeline.return_value = {
            "question": "How often do trains run?",
            "answer": (
                "Every 40 minutes "
                "(guide_marchwood.md)."
            ),
            "refused": False,
            "sources": [
                "guide_marchwood.md",
                "guide_eating.md",
            ],
            "best_distance": 0.208,
            "threshold": 0.6132,
        }

        response = self.client.post(
            "/ask",
            json={
                "question": "How often do trains run?"
            }
        )

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(
            data["supporting_sources"],
            ["guide_marchwood.md"]
        )

        self.assertEqual(
            len(data["retrieved_sources"]),
            2
        )

    @patch("app.ask_pipeline")
    def test_refusal(self, mock_pipeline):
        """Milestone 4: Refused answers have no supporting sources."""
        mock_pipeline.return_value = {
            "question": "How do I change engine oil?",
            "answer": "I don't have enough information about that.",
            "refused": True,
            "sources": [],
            "best_distance": 0.888,
            "threshold": 0.6132,
        }

        response = self.client.post(
            "/ask",
            json={
                "question": "How do I change engine oil?"
            }
        )

        data = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertTrue(data["refused"])
        self.assertEqual(data["supporting_sources"], [])


if __name__ == "__main__":
    unittest.main()