import unittest
from unittest.mock import patch
import beatapi_google_flow as api


class Tests(unittest.TestCase):
    @patch.object(api, "_call")
    def test_body(self, send):
        api.video("pan", "fast", "4K", "https://example.org/a.jpg")
        send.assert_called_once_with("videos/tasks", dict(model="veo-3.1", prompt="pan", quality="fast", resolution="4K", images=["https://example.org/a.jpg"], aspect_ratio="16:9"))
        self.assertRaises(ValueError, api.video, "x", "quality")
        self.assertRaises(ValueError, api.task, "../x")
        send.return_value = {"status":"failed"}
        self.assertRaises(RuntimeError, api.wait, "task_1")
        send.return_value = {"status":"succeeded", "output":{"media":[{"url":"foo"}]}}
        self.assertEqual(api.wait("task_1")[0]["url"], "foo")
