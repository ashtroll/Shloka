"""Turn raw records into the cleaned verse schema without rewording any source text.

Plan: md/M1_BUILD_PLAN.md, Part 5.

Constant to define (after Part 4):
    FIELD_MAP   sub-key -> {"kind": ..., "language": ...}

Functions to write:
    normalize_text(text) -> str
    extract_texts(record, field_map) -> list[dict]
    clean_record(raw, field_map, provenance) -> dict
"""
