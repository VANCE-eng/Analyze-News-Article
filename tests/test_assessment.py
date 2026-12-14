
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pythonAssessment import (
    count_specific_word,
    identify_most_common_word,
    calculate_average_word_length,
    count_paragraphs,
    count_sentences
)


class TestNewsArticleAnalysis(unittest.TestCase):

    def setUp(self):
        self.sample_text = (
            "Python is popular. "
            "Python is easy!\n\n"
            "Programming with Python is enjoyable."
        )

    def test_count_specific_word(self):
        self.assertEqual(
            count_specific_word(self.sample_text, "Python"), 3
        )

    def test_count_word_not_found(self):
        self.assertEqual(
            count_specific_word(self.sample_text, "Java"), 0
        )

    def test_count_word_case_insensitive(self):
        self.assertEqual(
            count_specific_word(self.sample_text, "PYTHON"), 3
        )

    def test_empty_search_word(self):
        self.assertEqual(
            count_specific_word(self.sample_text, ""), 0
        )

    def test_most_common_word(self):
        self.assertEqual(
            identify_most_common_word(self.sample_text), "python"
        )

    def test_empty_most_common_word(self):
        self.assertIsNone(identify_most_common_word(""))

    def test_average_word_length(self):
        self.assertAlmostEqual(
            calculate_average_word_length("cat dog"), 3.0
        )

    def test_empty_average_word_length(self):
        self.assertEqual(calculate_average_word_length(""), 0.0)

    def test_paragraph_count(self):
        self.assertEqual(count_paragraphs(self.sample_text), 2)

    def test_empty_paragraph_count(self):
        self.assertEqual(count_paragraphs(""), 1)

    def test_sentence_count(self):
        self.assertEqual(count_sentences(self.sample_text), 3)

    def test_empty_sentence_count(self):
        self.assertEqual(count_sentences(""), 1)


if __name__ == "__main__":
    unittest.main()
