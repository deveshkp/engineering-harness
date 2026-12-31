import json
import subprocess
import sys
import unittest


class Harness(unittest.TestCase):
    def test_routes(self):
        for fixture, expected in [("direct-version", "preview_candidate"),
                                  ("shared-platform", "check_platform")]:
            with self.subTest(fixture=fixture):
                output = subprocess.check_output([
                    sys.executable, "-m", "harness", "inspect",
                    "--repo", "fixtures/" + fixture])
                self.assertEqual(json.loads(output)["route"], expected)

    def test_missing_path(self):
        proc = subprocess.run([sys.executable, "-m", "harness", "inspect",
                               "--repo", "fixtures/missing"], capture_output=True)
        self.assertEqual(proc.returncode, 2)
