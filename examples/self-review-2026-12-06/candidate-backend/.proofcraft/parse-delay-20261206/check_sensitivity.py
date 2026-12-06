"""Exercise the same acceptance suite against the isolated original module."""

import importlib.util
import io
from pathlib import Path
import sys
import unittest


run_dir = Path(__file__).resolve().parent
project_dir = run_dir.parent.parent
sys.path.insert(0, str(project_dir))
import test_parse_delay

spec = importlib.util.spec_from_file_location(
    "original_parse_delay", run_dir / "original_parse_delay.py"
)
original = importlib.util.module_from_spec(spec)
spec.loader.exec_module(original)
test_parse_delay.parse_delay = original.parse_delay
suite = unittest.defaultTestLoader.loadTestsFromTestCase(test_parse_delay.ParseDelayTests)
result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
failed_methods = {
    test.id().split(" (", 1)[0].rsplit(".", 1)[-1]
    for test, _ in result.failures + result.errors
}
required = {
    "test_invalid_strings_raise_value_error",
    "test_out_of_range_strings_raise_value_error",
    "test_non_strings_raise_type_error",
}
print(f"Original fixture: {result.testsRun} methods executed")
print(f"Detected {len(result.failures)} failures and {len(result.errors)} errors")
for name in sorted(failed_methods):
    print(f"Detected: {name}")
missing = required - failed_methods
if missing:
    raise SystemExit(f"Sensitivity gap: {sorted(missing)}")
print("PASS: the same suite detects original syntax, range, and type defects.")
