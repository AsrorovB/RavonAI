
import unittest
from unittest.mock import patch, Mock

import app as app_module


class RavonAITests(unittest.TestCase):
    def setUp(self):
        app_module.app.config["TESTING"] = True
        self.client = app_module.app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    @patch("app.requests.get")
    def test_status_when_ollama_is_connected(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "models": [{"name": "qwen3.5:4b"}]
        }
        mock_get.return_value = mock_response

        response = self.client.get("/api/status")

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json["connected"])
        self.assertIn("qwen3.5:4b", response.json["models"])

    @patch("app.requests.get")
    def test_status_when_ollama_is_unavailable(self, mock_get):
        import requests
        mock_get.side_effect = requests.ConnectionError()

        response = self.client.get("/api/status")

        self.assertEqual(response.status_code, 503)
        self.assertFalse(response.json["connected"])

    def test_chat_rejects_empty_message(self):
        response = self.client.post(
            "/api/chat",
            json={"message": ""}
        )

        self.assertEqual(response.status_code, 400)

    @patch("app.requests.post")
    def test_chat_returns_ai_answer(self, mock_post):
        mock_response = Mock()
        mock_response.json.return_value = {
            "message": {"content": "Салом! Ман RavonAI ҳастам."}
        }
        mock_post.return_value = mock_response

        response = self.client.post(
            "/api/chat",
            json={
                "message": "Салом",
                "model": "qwen3.5:4b"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json["answer"],
            "Салом! Ман RavonAI ҳастам."
        )


if __name__ == "__main__":
    unittest.main()
