import unittest
from smartfix import explain

class ExplanationTests(unittest.TestCase):
    def test_missing_semicolon(self):
        cause, suggestion = explain("expected ';' before return")
        self.assertIn("semicolon", cause.lower())
        self.assertTrue(suggestion)

    def test_undeclared_name(self):
        cause, suggestion = explain("'count' was not declared in this scope")
        self.assertIn("declared", cause.lower())
        self.assertTrue(suggestion)

    def test_unknown_error_has_fallback(self):
        cause, suggestion = explain("some new compiler diagnostic")
        self.assertIn("starter version", cause.lower())
        self.assertTrue(suggestion)

if __name__ == "__main__":
    unittest.main()
