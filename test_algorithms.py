
from algorithms import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
    quick_sort
)

algorithms = [
    ("Bubble Sort", bubble_sort),
    ("Selection Sort", selection_sort),
    ("Insertion Sort", insertion_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort", quick_sort)
]

test_cases = [
    ("Empty List", [], []),
    ("Single Element", [5], [5]),
    ("Random List", [7, 3, 5, 2, 9], [2, 3, 5, 7, 9]),
    ("Sorted List", [1, 2, 3, 4], [1, 2, 3, 4]),
    ("Reverse Sorted", [4, 3, 2, 1], [1, 2, 3, 4]),
    ("Duplicate Values", [4, 2, 4, 1], [1, 2, 4, 4]),
    ("Negative Numbers", [-3, 5, -1, 0], [-3, -1, 0, 5]),
    ("Identical Values", [5, 5, 5], [5, 5, 5])
]

passed = 0
total = 0

for name, algorithm in algorithms:
    print("\n---", name, "---")

    for test_name, numbers, expected in test_cases:
        original = numbers.copy()
        result, comparisons, operations = algorithm(numbers)

        total += 1

        if result == expected and numbers == original:
            print(test_name + ": PASSED")
            passed += 1
        else:
            print(test_name + ": FAILED")

print("\nTotal Tests:", total)
print("Passed:", passed)
print("Failed:", total - passed)

if passed != total:
    raise SystemExit(1)
