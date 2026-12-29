"""Each checker fails on an example of the mistake it targets and passes on correct input."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_freshness  # noqa: E402
import check_generated_edits  # noqa: E402
import check_results_claims  # noqa: E402
import check_spec_refs  # noqa: E402


class SpecRefs(unittest.TestCase):
    SPEC = "# 1 Scope\n## 1.1 Inputs\n| S-1 | empty file |\nSee §1.1 and S-1.\n"

    def test_valid_references_pass(self):
        self.assertEqual(check_spec_refs.unresolved(self.SPEC), [])

    def test_broken_references_fail(self):
        problems = check_spec_refs.unresolved(self.SPEC + "See §2 and S-9.\n")
        self.assertEqual(len(problems), 2)


class ResultsClaims(unittest.TestCase):
    VALUES = check_results_claims.manifest_values({"accuracy": 0.912, "runs": [{"f1": 0.83}]})

    def test_supported_numbers_pass(self):
        text = "Accuracy was 91.2% and F1 was 0.83 in 2026."
        self.assertEqual(check_results_claims.unsupported(text, self.VALUES, {}), [])

    def test_typed_number_fails(self):
        problems = check_results_claims.unsupported("Accuracy was 94%.", self.VALUES, {})
        self.assertEqual(len(problems), 1)

    def test_allowlisted_token_passes(self):
        allow = {"1.5": "version number"}
        self.assertEqual(check_results_claims.unsupported("Version 1.5.", self.VALUES, allow), [])


class Freshness(unittest.TestCase):
    def test_changed_input_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "samples.csv"
            data.write_text("a,b\n", encoding="utf-8")
            record = {"result": "accuracy.json",
                      "inputs": {"samples.csv": hashlib.sha256(data.read_bytes()).hexdigest()}}
            provenance = Path(tmp) / "accuracy.provenance.json"
            provenance.write_text(json.dumps(record), encoding="utf-8")
            self.assertEqual(check_freshness.stale_inputs(str(provenance)), [])
            data.write_text("a,b\n1,2\n", encoding="utf-8")
            self.assertEqual(len(check_freshness.stale_inputs(str(provenance))), 1)


class GeneratedEdits(unittest.TestCase):
    def test_hand_edit_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "options.txt").write_text("--show-empty\n", encoding="utf-8")
            (root / "make_reference.py").write_text(
                "import sys\n"
                "opts = open('options.txt', encoding='utf-8').read()\n"
                "open(sys.argv[1], 'w', encoding='utf-8').write('# Options\\n' + opts)\n",
                encoding="utf-8")
            (root / "reference.md").write_text("# Options\n--show-empty\n", encoding="utf-8")
            manifest = root / "generated.json"
            manifest.write_text(json.dumps([{
                "output": "reference.md",
                "command": [sys.executable, "make_reference.py", "{tmp}"],
                "source": "options.txt"}]), encoding="utf-8")
            self.assertEqual(check_generated_edits.check(str(manifest)), [])
            (root / "reference.md").write_text("# Options\n--show-empty (edited)\n", encoding="utf-8")
            self.assertEqual(len(check_generated_edits.check(str(manifest))), 1)


if __name__ == "__main__":
    unittest.main()
