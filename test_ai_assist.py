import unittest
from ai_assist import build_request, CASE


class AssistantRequestTests(unittest.TestCase):
    def test_request_contains_synthetic_case(self):
        request = build_request("example-model")
        self.assertEqual(request["model"], "example-model")
        self.assertEqual(request["messages"][1]["content"], CASE)
