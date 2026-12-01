"""Tests for shloka.data.clean. Plan: Part 5.

Tests to write:
    - normalize_text: decomposed and composed forms become equal (NFC);
      line breaks survive; repeated spaces collapse; \r\n becomes \n
    - extract_texts: right entries in (contributor_key, field_type) order;
      empty texts skipped; unmapped sub-keys get kind "unknown"
    - clean_record: output has every schema field with the right types
"""
