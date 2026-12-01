"""Project-wide constants: dataset source, pinned revision and folder paths.

Plan: md/M1_BUILD_PLAN.md, Part 0.

Constants to define:
    DATASET_ID        Hugging Face dataset name
    DATASET_FILENAME  path of the file inside the dataset repo
    DATASET_REVISION  exact commit hash (dataset page > Files and versions > History)
    PROJECT_ROOT      folder that contains pyproject.toml, built from __file__
    RAW_DIR           PROJECT_ROOT / "data" / "raw"
    PROCESSED_DIR     PROJECT_ROOT / "data" / "processed"
    OUTPUT_FILENAME   "gita_v1.jsonl"
    SCHEMA_VERSION    1
"""
