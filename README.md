
# C++ Divisible Sum Pairs
[![C++ CI](https://github.com/cavusogluercument/cpp-divisible-sum-pairs/actions/workflows/ci.yml/badge.svg)](https://github.com/cavusogluercument/cpp-divisible-sum-pairs/actions/workflows/ci.yml)
![C++](https://img.shields.io/badge/C%2B%2B-17-blue)
![Build](https://img.shields.io/badge/Build-GNU%20Make-orange)
![License](https://img.shields.io/badge/License-MIT-green)
![Algorithm](https://img.shields.io/badge/Algorithm-Modular%20Arithmetic-blue)
![Interface](https://img.shields.io/badge/Interface-CLI-purple)

## Overview

A C++17 command-line application designed to identify
integer index pairs whose sums are divisible by a
specified divisor.

The project demonstrates algorithm design, modular
arithmetic, randomized array generation, pointer-based
operations, and fundamental C++ programming concepts.

## Project Objectives

- Generate randomized integer arrays.
- Identify pairs satisfying a divisibility condition.
- Prevent duplicate index-pair comparisons.
- Apply modular arithmetic to algorithmic problems.
- Demonstrate pointer and reference usage.
- Provide a structured command-line application.

## Mathematical Foundation

Given an integer array A and a positive divisor k,
a pair of indices (i, j) is considered valid when:

    0 <= i < j < n

and:

    (A[i] + A[j]) % k == 0

Each unique index pair is evaluated only once.

## Algorithm Workflow

1. Obtain the array size and divisor.
2. Generate an array of random integers.
3. Iterate through all unique index pairs.
4. Calculate the sum of each pair.
5. Check whether the sum is divisible by the divisor.
6. Identify and count all valid pairs.
7. Display the results.

## Key Features

- Randomized integer array generation
- Modular arithmetic
- Unique index-pair identification
- Dynamic array storage
- Pointer-based operations
- Reference-based function parameters
- Command-line interface

## Example

Given the following array:

    Array: [1, 3, 2, 6, 1, 2]
    Divisor: 3

Valid index pairs using zero-based indexing:

| Index Pair | Values | Sum |
|---|---|---|
| (0, 2) | 1 + 2 | 3 |
| (0, 5) | 1 + 2 | 3 |
| (1, 3) | 3 + 6 | 9 |
| (2, 4) | 2 + 1 | 3 |
| (4, 5) | 1 + 2 | 3 |

Total valid pairs:

    5

## Algorithm Complexity

| Operation | Complexity |
|---|---|
| Array generation | O(n) |
| Pair identification | O(n²) |
| Array storage | O(n) |
| Auxiliary space for counting | O(1) |

The pair identification algorithm uses nested loops
to evaluate all unique index combinations.

The total number of possible comparisons is:

    n * (n - 1) / 2

## Technologies Used

- C++17
- Standard Template Library (STL)
- Modular arithmetic
- Randomized algorithms
- Pointer and reference operations
- Mersenne Twister random number generator

## Planned Project Structure

    cpp-divisible-sum-pairs/
    ├── .github/
    │   └── workflows/
    │       └── ci.yml
    ├── .vscode/
    │   ├── tasks.json
    │   └── launch.json
    ├── src/
    │   └── divisible_sum_pairs.cpp
    ├── tests/
    │   └── test_divisible_sum_pairs.py
    ├── .gitignore
    ├── LICENSE
    ├── Makefile
    └── README.md

## Build and Run

The following commands are intended for the completed
project structure.

### Using GNU Make

Build the application:

```bash
make
```

Build and run:

```bash
make run
```

Run automated tests:

```bash
make test
```

Clean generated files:

```bash
make clean
```

On Windows with MinGW, use mingw32-make if required.

### Manual Compilation

```bash
g++ -std=c++17 -Wall -Wextra -Wpedantic -O2 src/divisible_sum_pairs.cpp -o divisible_sum_pairs
```

### Execution

Windows:

```powershell
.\divisible_sum_pairs.exe
```

Linux and macOS:

```bash
./divisible_sum_pairs
```

## Requirements

- C++17-compatible compiler
- GCC, MinGW, or Clang
- GNU Make (optional)
- Python 3 (for planned automated tests)
- Visual Studio Code (optional)
- GDB or LLDB (optional)

## Development Roadmap

- [ ] English source code and console interface
- [ ] Input validation and error handling
- [ ] Cross-platform build automation
- [ ] Visual Studio Code configuration
- [ ] Automated functional tests
- [ ] GitHub Actions CI validation

## Future Improvements

- O(n) pair-counting algorithm using remainder frequencies
- Hash map-based optimization
- Negative integer support
- Custom array input
- Configurable random number generation
- Deterministic random seeds
- Performance benchmarking
- Large-scale dataset processing

## License

This project is licensed under the MIT License.
See the LICENSE file for details.

## Author

**Ercüment Çavuşoğlu**

Electrical and Electronics Engineer

GitHub: [cavusogluercument](https://github.com/cavusogluercument)
