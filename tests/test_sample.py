"""Small independent test cases to demonstrate native test selection.

---
kind: tests
component: sample
purpose: Distinguish a single test execution from the whole test file.
context:
  experiment: docs/experiment.md
---
"""


def test_addition():
    """Check a single selected arithmetic test."""
    assert 2 + 3 == 5


def test_multiplication():
    """Check that the second test is run only when requested."""
    assert 3 * 4 == 12
