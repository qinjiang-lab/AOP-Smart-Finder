# -*- coding: utf-8 -*-
"""Shared path configuration for AOP-Smart-Finder scripts."""

import os
from pathlib import Path


# This file is located at <project root>/Script/ASF_paths.py.
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent

# Two different File folders have different purposes:
#   <project root>/File       -> AOP-Wiki XML, JSON and KE index
#   <project root>/Script/File -> prompt-template TXT files
FILE_DIR = PROJECT_ROOT / "File"
PROMPT_DIR = SCRIPT_DIR / "File"
MERGE_DIR = PROJECT_ROOT / "merge"

INPUT_WORD = os.environ.get("INPUT_WORD", "").strip()


def _read_path_env(*names):
    """Return the first non-empty path environment variable, if present."""
    for name in names:
        value = os.environ.get(name, "").strip()
        if value:
            path = Path(value).expanduser()
            if not path.is_absolute():
                path = PROJECT_ROOT / path
            return path.resolve()
    return None


# Main.py sets ASF_INPUT_FILE and ASF_WORK_DIR. INPUT_FILE is kept as a
# compatibility fallback for the earlier launcher implementation.
INPUT_FILE = _read_path_env("ASF_INPUT_FILE", "INPUT_FILE")
WORK_DIR = _read_path_env("ASF_WORK_DIR")

# Backward-compatible fallback for running an individual script manually
# with INPUT_WORD set in the environment.
if INPUT_FILE is None and INPUT_WORD:
    for suffix in (".xls", ".xlsx"):
        candidate = PROJECT_ROOT / f"{INPUT_WORD}{suffix}"
        if candidate.is_file():
            INPUT_FILE = candidate.resolve()
            break

if WORK_DIR is None and INPUT_WORD:
    WORK_DIR = (PROJECT_ROOT / INPUT_WORD).resolve()
