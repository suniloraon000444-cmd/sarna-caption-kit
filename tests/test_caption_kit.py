"""Tests for caption_kit.py — run with: python -m pytest tests/ -q
(or plain: python tests/test_caption_kit.py)
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from caption_kit import AI_NOTE, HOOK, TOPICS, check_hashtags, make_caption


class TestMakeCaption(unittest.TestCase):
    def test_caption_has_all_parts(self):
        caption = make_caption("sarhul")
        self.assertIn(HOOK, caption)
        self.assertIn(TOPICS["sarhul"]["title"], caption)
        self.assertIn(TOPICS["sarhul"]["question"], caption)
        self.assertIn(AI_NOTE, caption)
        self.assertIn("#Sarhul", caption)

    def test_ai_note_can_be_left_out(self):
        self.assertNotIn(AI_NOTE, make_caption("pahan", ai_note=False))

    def test_custom_question_replaces_default(self):
        caption = make_caption("karam", question="आपके यहाँ करम कब मनता है?")
        self.assertIn("आपके यहाँ करम कब मनता है?", caption)
        self.assertNotIn(TOPICS["karam"]["question"], caption)

    def test_every_topic_asks_a_question(self):
        # A caption without a question gets views but no comments.
        for key, topic in TOPICS.items():
            with self.subTest(topic=key):
                self.assertTrue(topic["question"].strip().endswith("?"))
                self.assertTrue(topic["tags"])


class TestCheckHashtags(unittest.TestCase):
    def test_flags_word_missing_hash(self):
        self.assertEqual(check_hashtags("Jai SarnaDharma"), ["SarnaDharma"])

    def test_tagged_word_passes(self):
        self.assertEqual(check_hashtags("Jai #SarnaDharma"), [])


if __name__ == "__main__":
    unittest.main()


class TestV11(unittest.TestCase):
    def test_new_topics_present(self):
        for key in ("dhumkuria", "hadiya", "sarna-code", "parha", "naam-alag"):
            self.assertIn(key, TOPICS)

    def test_nagpuri_hook(self):
        caption = make_caption("sarhul", nagpuri=True)
        self.assertIn("हामर पहचान हेके", caption)
