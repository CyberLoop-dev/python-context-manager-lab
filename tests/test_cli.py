import unittest
from context_manager_lab.cli import TraceContext


class TraceContextTests(unittest.TestCase):
    def test_suppression_is_opt_in(self):
        manager = TraceContext("test")
        self.assertFalse(manager.__exit__(ValueError, ValueError("x"), None))
        suppressing = TraceContext("test", suppress_errors=True)
        self.assertTrue(suppressing.__exit__(ValueError, ValueError("x"), None))
        self.assertFalse(suppressing.__exit__(TypeError, TypeError("x"), None))


if __name__ == "__main__":
    unittest.main()
