
"""
Project: Divisible Sum Pairs
Author: Ercument Cavusoglu
Description: Automated functional tests
License: MIT
"""

import os
import re
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

EXECUTABLE = ROOT / (
    "divisible_sum_pairs.exe"
    if os.name == "nt"
    else "divisible_sum_pairs"
)


class DivisibleSumPairsTests(unittest.TestCase):

    def run_program(self, input_data):
        return subprocess.run(
            [str(EXECUTABLE)],
            input=input_data,
            capture_output=True,
            text=True,
            cwd=ROOT,
            timeout=30
        )

    def validate_output(self, n, k):
        result = self.run_program(f"{n}\n{k}\n")

        self.assertEqual(result.returncode, 0)

        array_match = re.search(
            r"Generated array:\s*\[([^\]]*)\]",
            result.stdout
        )

        self.assertIsNotNone(array_match)

        values = [
            int(value.strip())
            for value in array_match.group(1).split(",")
        ]

        # Validate array size and random number range.
        self.assertEqual(len(values), n)

        for value in values:
            self.assertTrue(-1000 <= value <= 1000)

        # Calculate the expected valid index pairs.
        expected_pairs = {
            (i, j)
            for i in range(n)
            for j in range(i + 1, n)
            if (values[i] + values[j]) % k == 0
        }

        # Extract the pairs reported by the application.
        reported_pairs = [
            (int(i), int(j))
            for i, j in re.findall(
                r"\((\d+),\s*(\d+)\)\s*->",
                result.stdout
            )
        ]

        # Verify mathematical correctness and uniqueness.
        self.assertEqual(set(reported_pairs), expected_pairs)
        self.assertEqual(len(reported_pairs), len(expected_pairs))

        # Validate the reported pair count.
        count_match = re.search(
            r"Total valid pairs:\s*(\d+)",
            result.stdout
        )

        self.assertIsNotNone(count_match)
        self.assertEqual(
            int(count_match.group(1)),
            len(expected_pairs)
        )

        if not expected_pairs:
            self.assertIn(
                "No valid pairs found.",
                result.stdout
            )

    def test_minimum_array_size(self):
        self.validate_output(3, 2)

    def test_standard_input(self):
        self.validate_output(10, 5)

    def test_medium_array(self):
        self.validate_output(100, 7)

    def test_maximum_array_size(self):
        self.validate_output(999, 99)

    def test_minimum_divisor(self):
        self.validate_output(20, 2)

    def test_maximum_divisor(self):
        self.validate_output(20, 99)

    def test_invalid_small_array_size(self):
        result = self.run_program("2\n5\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Error", result.stderr)

    def test_invalid_large_array_size(self):
        result = self.run_program("1000\n5\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Error", result.stderr)

    def test_invalid_small_divisor(self):
        result = self.run_program("10\n1\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Error", result.stderr)

    def test_invalid_large_divisor(self):
        result = self.run_program("10\n100\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Error", result.stderr)

    def test_zero_divisor(self):
        result = self.run_program("10\n0\n")
        self.assertNotEqual(result.returncode, 0)

    def test_non_numeric_array_size(self):
        result = self.run_program("abc\n")
        self.assertNotEqual(result.returncode, 0)

    def test_non_numeric_divisor(self):
        result = self.run_program("10\nabc\n")
        self.assertNotEqual(result.returncode, 0)

    def test_randomized_consistency(self):
        for _ in range(5):
            self.validate_output(30, 7)


if __name__ == "__main__":
    unittest.main(verbosity=2)
