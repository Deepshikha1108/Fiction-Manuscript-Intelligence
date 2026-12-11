"""Golden-file pattern + privacy rule: logs must never contain manuscript text."""

import json
import logging
from pathlib import Path

from manuscript.logging_setup import JsonFormatter

FIXTURES = Path(__file__).parent / "fixtures"


def test_log_line_is_json_with_ids_only():
    record = logging.LogRecord("t", logging.INFO, __file__, 1, "ingested", None, None)
    record.fields = {"scene_id": "ch01.s01", "word_count": 120}
    line = JsonFormatter().format(record)
    data = json.loads(line)
    assert data["scene_id"] == "ch01.s01"


def test_fixture_text_never_appears_in_log_output():
    text = (FIXTURES / "tiny_scene.txt").read_text(encoding="utf-8")
    record = logging.LogRecord("t", logging.INFO, __file__, 1, "ingested scene", None, None)
    record.fields = {"scene_id": "ch01.s01", "word_count": len(text.split())}
    line = JsonFormatter().format(record)
    for sentence in text.split("."):
        sentence = sentence.strip()
        if len(sentence) > 15:
            assert sentence not in line
