"""Small no-server checks for the local inference API handler."""
import asyncio
import json
import unittest

from openvino_service import State, app, compiled, health, infer


class OpenVINOServiceTest(unittest.TestCase):
    def test_model_loaded_for_cpu(self):
        self.assertIsNotNone(compiled, health())
        self.assertEqual(health()["engine"], "openvino_cpu")

    def test_api_handler_returns_model_scores(self):
        state = State(soil_health=28, water_quality=24, pollution=82,
                      biodiversity=16, vegetation_coverage=20,
                      wildlife_population=1,
                      available_resources={"wood": 2, "seeds": 1, "scrap": 1, "plastic": 1})
        result = infer(state)
        self.assertEqual(result["engine"], "openvino_cpu")
        self.assertTrue(result["is_machine_learning"])
        self.assertEqual(result["device"], "CPU")
        self.assertIn(result["recommendations"][0]["action"], {
            "water_purification", "soil_remediation",
            "vegetation_restoration", "wildlife_habitat_restoration"})
        self.assertGreaterEqual(result["recommendations"][0]["confidence"], 0)
        self.assertLessEqual(result["recommendations"][0]["confidence"], 1)

    def test_endpoint_is_registered(self):
        routes = {(method, route.path) for route in app.routes
                  for method in getattr(route, "methods", set())}
        self.assertIn(("POST", "/api/ai/recommendations"), routes)

    def test_http_route_executes_openvino_and_allows_game_origin(self):
        payload = json.dumps({"soil_health": 28, "water_quality": 24, "pollution": 82,
                              "biodiversity": 16, "vegetation_coverage": 20,
                              "wildlife_population": 1,
                              "available_resources": {"wood": 2, "seeds": 1, "scrap": 1, "plastic": 1},
                              "progress": {"chapter": 0, "planted": 0}}).encode()
        sent = []
        async def receive(): return {"type": "http.request", "body": payload, "more_body": False}
        async def send(message): sent.append(message)
        scope = {"type": "http", "asgi": {"version": "3.0", "spec_version": "2.3"},
                 "http_version": "1.1", "method": "POST", "scheme": "http",
                 "path": "/api/ai/recommendations", "raw_path": b"/api/ai/recommendations",
                 "query_string": b"", "root_path": "", "headers": [
                     (b"host", b"127.0.0.1:8010"), (b"origin", b"http://localhost:4173"),
                     (b"content-type", b"application/json"),
                     (b"content-length", str(len(payload)).encode())],
                 "client": ("127.0.0.1", 54321), "server": ("127.0.0.1", 8010)}
        asyncio.run(app(scope, receive, send))
        status = next(message["status"] for message in sent if message["type"] == "http.response.start")
        headers = dict(next(message["headers"] for message in sent if message["type"] == "http.response.start"))
        body = json.loads(b"".join(message.get("body", b"") for message in sent if message["type"] == "http.response.body"))
        self.assertEqual(status, 200)
        self.assertEqual(headers.get(b"access-control-allow-origin"), b"http://localhost:4173")
        self.assertEqual(body["engine"], "openvino_cpu")
        self.assertTrue(body["is_machine_learning"])

    def test_distinct_ecosystem_profiles_change_recommendation(self):
        profiles = [
            State(soil_health=90, water_quality=5, pollution=80, biodiversity=40, vegetation_coverage=45, wildlife_population=3),
            State(soil_health=5, water_quality=90, pollution=10, biodiversity=50, vegetation_coverage=55, wildlife_population=5),
            State(soil_health=70, water_quality=80, pollution=10, biodiversity=55, vegetation_coverage=5, wildlife_population=5, available_resources={"seeds": 10}),
            State(soil_health=80, water_quality=85, pollution=5, biodiversity=70, vegetation_coverage=75, wildlife_population=0),
        ]
        actions = [infer(profile)["recommendations"][0]["action"] for profile in profiles]
        self.assertEqual(actions, ["water_purification", "soil_remediation",
                                   "vegetation_restoration", "wildlife_habitat_restoration"])


if __name__ == "__main__":
    unittest.main()
