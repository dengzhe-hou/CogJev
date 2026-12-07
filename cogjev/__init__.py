"""One entry point for the 24 CogJev tasks in 27 evaluated modes.

The package dispatches each mode to the original task runner and scorer that
produced the accepted results. Selected action rules and their sampling conventions are documented
separately from source prompts, histories, inputs and scoring targets.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = '0.2.0rc1'


def getenv(name, default=None):
    """COGJEV_<name>, or S1COGBENCH_<name>, its name before the rename, when only that one is set."""
    return os.environ.get(f'COGJEV_{name}', os.environ.get(f'S1COGBENCH_{name}', default))
