
/*
 * Project: Divisible Sum Pairs
 * Author: Ercument Cavusoglu
 * Standard: C++17
 * License: MIT
 */

#include <iostream>
#include <vector>
#include <random>

// Fill the array with random integers between -1000 and 1000.
void fillRandom(std::vector<int>& arr)
{
    std::random_device rd;
    std::mt19937 generator(rd());
    std::uniform_int_distribution<int> distribution(-1000, 1000);

    for (int& value : arr)
    {
        value = distribution(generator);
    }
}

// Check whether the sum of two integers is divisible by k.
bool isDivisible(const int* first, const int* second, int k)
{
    return (*first + *second) % k == 0;
}

int main()
{
    int n = 0;
    int k = 0;

    std::cout << "========================================\n";
    std::cout << "       DIVISIBLE SUM PAIRS - C++17\n";
    std::cout << "========================================\n\n";

    // Validate the array size.
    std::cout << "Enter array size (3-999): ";

    if (!(std::cin >> n) || n <= 2 || n >= 1000)
    {
        std::cerr << "Error: Array size must be between 3 and 999.\n";
        return 1;
    }

    // Validate the divisor.
    std::cout << "Enter divisor (2-99): ";

    if (!(std::cin >> k) || k <= 1 || k >= 100)
    {
        std::cerr << "Error: Divisor must be between 2 and 99.\n";
        return 1;
    }

    // Create and populate the dynamic array.
    std::vector<int> arr(n);
    fillRandom(arr);

    // Display the generated array.
    std::cout << "\nGenerated array:\n[";

    for (int i = 0; i < n; ++i)
    {
        std::cout << arr[i];

        if (i < n - 1)
        {
            std::cout << ", ";
        }
    }

    std::cout << "]\n";

    int pairCount = 0;

    std::cout << "\nValid index pairs:\n";

    // Evaluate each unique index pair exactly once.
    for (int i = 0; i < n - 1; ++i)
    {
        for (int j = i + 1; j < n; ++j)
        {
            if (isDivisible(&arr[i], &arr[j], k))
            {
                std::cout << "(" << i << ", " << j << ")"
                          << " -> "
                          << arr[i] << " + " << arr[j]
                          << " = " << arr[i] + arr[j]
                          << "\n";

                ++pairCount;
            }
        }
    }

    // Handle cases where no valid pair exists.
    if (pairCount == 0)
    {
        std::cout << "No valid pairs found.\n";
    }

    // Display the final result.
    std::cout << "\n----------------------------------------\n";
    std::cout << "Total valid pairs: " << pairCount << "\n";
    std::cout << "----------------------------------------\n";

    return 0;
}
