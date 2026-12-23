"""Tests for tools/check_badges.py (stdlib unittest, offline)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_badges import audit  # noqa: E402

PY_BADGE = ("![Python](https://img.shields.io/badge/Python-3776AB"
            "?style=for-the-badge&logo=python&logoColor=white)")
PY_FLAT = ("[![Python](https://img.shields.io/badge/Python-3776AB"
           "?style=flat-square&logo=python&logoColor=white)]"
           "(https://github.com/example/project)")
CPP_A = ("[![C++](https://img.shields.io/badge/C%2B%2B-00599C"
         "?style=flat-square&logo=cplusplus&logoColor=white)]"
         "(https://github.com/example/cpp-one)")
CPP_B = CPP_A.replace("cpp-one", "cpp-two")


class AuditTest(unittest.TestCase):
    def test_exact_repeat_same_link_is_true_duplicate(self):
        result = audit(PY_FLAT + "\n" + PY_FLAT)
        self.assertEqual(len(result["findings"]), 1)
        self.assertIn("true duplicate", result["findings"][0])

    def test_same_label_different_style_is_contextual(self):
        result = audit(PY_BADGE + "\n" + PY_FLAT)
        self.assertEqual(result["findings"], [])
        self.assertEqual(len(result["contextual"]), 1)

    def test_same_image_different_repos_is_contextual(self):
        result = audit(CPP_A + "\n" + CPP_B)
        self.assertEqual(result["findings"], [])
        self.assertEqual(len(result["contextual"]), 1)

    def test_banned_label_and_empty_alt_flagged(self):
        text = ("![](https://img.shields.io/badge/Student-000000"
                "?style=for-the-badge)")
        result = audit(text)
        self.assertTrue(any("banned wording" in f
                            for f in result["findings"]))
        self.assertTrue(any("empty alt" in f for f in result["findings"]))

    def test_no_badges(self):
        result = audit("# hello\nno badges here")
        self.assertEqual(result["badges"], [])
        self.assertEqual(result["findings"], [])


if __name__ == "__main__":
    unittest.main()
