"""Check raw and cleaned records. Validators return a list of problems; empty means OK.

Plan: md/M1_BUILD_PLAN.md, Parts 3 and 6.

Functions to write:
    parse_verse_id(verse_id) -> tuple[int, int]            (Part 3)
    validate_raw_records(records, expected_count) -> list[str]   (Part 3)
    verse_sort_key(verse_id) -> tuple[int, int]            (Part 6)
    validate_clean_records(records) -> list[str]           (Part 6)
"""
