"""Tests for shloka.data.validate. Plan: Parts 3 and 6.

Tests to write:
    - parse_verse_id: "BG2.47" -> (2, 47); malformed ids raise ValueError
    - validate_raw_records: one valid record -> []; then break one thing at a
      time (duplicate id, empty slok, id not matching chapter/verse) and check
      that exactly that problem is reported
    - verse_sort_key: ["BG2.10", "BG2.9", "BG10.1", "BG1.1"] sorts to
      ["BG1.1", "BG2.9", "BG2.10", "BG10.1"]
    - validate_clean_records: a correct record -> []; a missing author is reported
"""
