import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

def run(path):
    return json.loads(subprocess.check_output([sys.executable, "-m", "spring_migration", "inspect", str(path), "--json"]))

class Discovery(unittest.TestCase):
    def test_direct(self):
        data = run("fixtures/direct-version")
        self.assertEqual(data["route"], "preview_candidate")
        self.assertEqual(data["findings"][0]["declared_version"], "3.5.3")
        self.assertEqual(data["target"], "4.1.3")

    def test_shared(self):
        data = run("fixtures/shared-platform")
        self.assertEqual(data["route"], "check_platform")
        self.assertEqual(data["findings"][0]["declared_version"], "2.8.0")
        self.assertIsNone(data["resolved_boot_version"])

    def test_mixed(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp,"build.gradle").write_text("".join(p.read_text() for p in sorted(Path("fixtures").glob("*/build.gradle"))))
            data = run(tmp)
            self.assertEqual(data["route"], "review")
            self.assertEqual([x["kind"] for x in data["findings"]], ["plugin","runtime_platform"])

    def test_unknown(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp,"build.gradle.kts").write_text('id("org.springframework.boot") version bootVersion')
            self.assertEqual(run(tmp)["route"], "review")

    def test_repeatable(self):
        def snapshot():
            return {p:p.read_bytes() for p in Path("fixtures").rglob("*") if p.is_file()}
        before = snapshot()
        for p in Path("fixtures").iterdir():
            self.assertEqual(run(p), run(p))
        self.assertEqual(before, snapshot())
