"""Tests for shloka.data.write. Plan: Part 7.

Tests to write:
    - writing the same records twice gives files with the same SHA-256
    - reading the written file back with read_jsonl returns the original records
    - the written file uses \n line endings, not \r\n (check the raw bytes)
"""
