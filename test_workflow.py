import unittest

from workflow import SAMPLE, load_input, summarize


class WorkflowTests(unittest.TestCase):
    def test_synthetic_input(self):
        result = summarize(load_input(SAMPLE))
        self.assertEqual(result["line_numbers"], [4, 5])
        self.assertEqual(result["placeholder_count"], 2)

    def test_clean_and_case_insensitive(self):
        self.assertEqual(summarize("This draft is ready.")["placeholder_count"], 0)
        self.assertEqual(summarize("Start\nReview [todo]")["line_numbers"], [2])


if __name__ == "__main__":
    unittest.main()
