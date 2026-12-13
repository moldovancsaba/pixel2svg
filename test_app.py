"""The HTTP API. Run: .venv/bin/python -m unittest (needs requirements-dev.txt)."""

import io
import os
import unittest
from unittest import mock

from fastapi.testclient import TestClient
from PIL import Image

import app as service
from converter import DEFAULT_COLORS, PRESETS


def square():
    image = Image.new("RGBA", (40, 40))
    image.paste((20, 60, 200, 255), (10, 10, 30, 30))
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    return buffer.getvalue()


class ApiTest(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.dict(os.environ, {"API_KEYS": ""})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.client = TestClient(service.app)

    def post(self, data=None, query="", headers=None):
        files = {"file": ("a.png", square() if data is None else data)}
        return self.client.post("/api/v1/convert" + query, files=files, headers=headers)

    def test_converts_and_allows_other_sites(self):
        response = self.post(headers={"Origin": "https://example.com"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["content-type"], "image/svg+xml")
        self.assertEqual(response.headers["access-control-allow-origin"], "*")
        self.assertIn('fill="#143cc8"', response.text)

    def test_errors_are_one_message(self):
        for response, status in (
            (self.post(b"junk"), 422),
            (self.post(query="?colors=99"), 422),
            (self.client.post("/api/v1/convert"), 422),
        ):
            self.assertEqual(response.status_code, status)
            self.assertIsInstance(response.json()["detail"], str)
        with mock.patch.object(service, "MAX_BYTES", 10):
            self.assertEqual(self.post().status_code, 413)

    def test_takes_a_preset(self):
        self.assertEqual(self.post(query="?preset=painting").status_code, 200)
        self.assertEqual(self.post(query="?preset=photo&colors=16").status_code, 200)
        self.assertEqual(self.post(query="?preset=oil").status_code, 422)
        schema = self.client.get("/openapi.json").json()
        parameters = schema["paths"]["/api/v1/convert"]["post"]["parameters"]
        preset = next(p for p in parameters if p["name"] == "preset")
        self.assertEqual(tuple(preset["schema"]["enum"]), PRESETS)

    def test_keys_are_required_once_set(self):
        os.environ["API_KEYS"] = "first, second"
        self.assertEqual(self.post().status_code, 401)
        self.assertEqual(self.post(headers={"X-API-Key": "wrong"}).status_code, 401)
        self.assertEqual(self.post(headers={"X-API-Key": "second"}).status_code, 200)
        self.assertEqual(self.post(headers={"Authorization": "Bearer first"}).status_code, 200)
        self.assertEqual(self.client.get("/api/v1/health").json(), {"status": "ok"})

    def test_old_address_still_works_but_is_not_advertised(self):
        files = {"file": ("a.png", square())}
        self.assertEqual(self.client.post("/convert", files=files).status_code, 200)
        os.environ["API_KEYS"] = "first"
        self.assertEqual(self.client.post("/convert", files=files).status_code, 401)
        self.assertNotIn("/convert", self.client.get("/openapi.json").json()["paths"])

    def test_page_starts_at_the_same_colour_count_as_the_api(self):
        page = self.client.get("/").text
        self.assertIn(f'max="64" value="{DEFAULT_COLORS}"', page)
        self.assertIn(f'for="colors">{DEFAULT_COLORS}</output>', page)

    def test_publishes_its_specification(self):
        spec = self.client.get("/openapi.json").json()
        convert = spec["paths"]["/api/v1/convert"]["post"]
        self.assertIn("image/svg+xml", convert["responses"]["200"]["content"])
        self.assertEqual(len(spec["components"]["securitySchemes"]), 2)
        self.assertIn("## Quick start", spec["info"]["description"])


if __name__ == "__main__":
    unittest.main()
