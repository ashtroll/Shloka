"""Build the cleaned Gita dataset from the pinned public source.

Plan: md/M1_BUILD_PLAN.md, Part 8.
Run with:  python scripts/build_dataset.py

Function to write:
    main() -> int     returns 0 on success, 1 if validation finds problems

Pipeline order:
    download, hash, read, validate raw, clean, validate clean, write, manifest, summary
"""
