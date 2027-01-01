import json
from pathlib import Path
import tempfile
import unittest
from studio.__main__ import compile_plan

class TestPlan(unittest.TestCase):
    def setUp(self):
        self.plan = compile_plan(Path("productions/tudor-dynasty/S01E01/episode.json"))

    def test_opening(self):
        self.assertEqual([s["set"] for s in self.plan["shots"]], ["field", "crown", "record"])

    def test_validation(self):
        first = self.plan["shots"][0]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "plan.json"
            for key, value in [("id", "../escape"), ("id", "s020"), ("caption", ""),
                               ("claim", "unknown"), ("set", "unknown"), ("line", "x"*501)]:
                with self.subTest(key=key):
                    old = first[key]
                    first[key] = value
                    path.write_text(json.dumps(self.plan))
                    with self.assertRaises((ValueError, KeyError)):
                        compile_plan(path)
                    first[key] = old

    def test_mcp(self):
        try:
            from studio.server import episode_plan
        except ModuleNotFoundError as exc:
            if exc.name == "mcp":
                self.skipTest("Requires container dependencies")
            raise
        self.assertEqual(episode_plan("tudor-dynasty", "S01E01"), self.plan)
        with self.assertRaises(ValueError):
            episode_plan("../outside", "S01E01")
