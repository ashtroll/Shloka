"""Write cleaned records and the manifest so the output is byte-identical every run.

Plan: md/M1_BUILD_PLAN.md, Part 7.

Functions to write:
    write_jsonl(records, path) -> None
    build_manifest(...) -> dict
    write_manifest(manifest, path) -> None
"""
