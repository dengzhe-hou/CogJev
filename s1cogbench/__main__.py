"""python -m s1cogbench, the command before the rename to CogJev on 2026-11-30.

It runs python -m cogjev with the same arguments. It adds one notice on stderr, and its standard
output and exit code are those of python -m cogjev.
"""
import sys

print('S1CogBench is now CogJev, and python -m s1cogbench runs python -m cogjev.', file=sys.stderr)
from cogjev.cli import main  # noqa: E402

main()
