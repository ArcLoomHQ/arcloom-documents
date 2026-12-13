import unittest
from dataclasses import replace

from arcloom.contracts import Task
from arcloom_documents import DOCUMENT_PROFILE, REQUIRE_CITATION


class DocumentTests(unittest.TestCase):
    def test_answer_cites_retrieved_evidence(self):
        profile = replace(DOCUMENT_PROFILE, finish_checks=(REQUIRE_CITATION,))
        result = profile.build().run(Task("returns", "Can I return unopened items?"))
        self.assertEqual(result.status, "completed")
        self.assertIn("[returns#1]", result.answer)
        self.assertEqual(result.state.history[0].result["matches"][0]["id"], "returns#1")

    def test_no_matches(self):
        result = DOCUMENT_PROFILE.build().run(Task("absent", "Bitcoin?"))
        self.assertEqual(result.state.history[0].result["matches"], [])
        self.assertIn("do not answer", result.answer)
