# Sorting Algorithm Performance Analysis

## 1. Overview

This analysis compares the performance of five sorting algorithms:

- Bubble Sort
- Selection Sort
- Insertion Sort
- Merge Sort
- Quick Sort

Each algorithm was tested using random, sorted, and reverse-sorted datasets with sizes of 100, 500, 1000, 2000, and 5000 elements.

Each benchmark was repeated five times, and the average execution time was recorded. A total of 75 benchmark cases and 375 sorting executions were performed. All 75 recorded correctness checks passed.

## 2. Execution Time Comparison

The following table shows the average execution time in milliseconds for datasets containing 5000 elements.

| Algorithm      | Random | Sorted | Reverse Sorted |
| -------------- | -----: | -----: | -------------: |
| Bubble Sort    | 832.04 |   0.20 |         987.27 |
| Selection Sort | 385.91 | 381.91 |         439.05 |
| Insertion Sort | 433.18 |   0.41 |         954.27 |
| Merge Sort     |   7.04 |   5.83 |           5.84 |
| Quick Sort     |   5.06 | 594.70 |         379.07 |

Lower execution time indicates better performance.

## 3. Random Dataset Analysis

![Random Dataset Performance](random_data_performance.png)

Quick Sort performed the best on random data, completing the sorting process in approximately 5.06 milliseconds for 5000 elements. Merge Sort was the second fastest at 7.04 milliseconds.

Bubble Sort was the slowest, taking approximately 832.04 milliseconds.

These results are consistent with the average-case time complexity of O(n log n) for Quick Sort and Merge Sort, compared to O(n²) for Bubble Sort, Selection Sort, and Insertion Sort.

## 4. Sorted Dataset Analysis

![Sorted Dataset Performance](sorted_data_performance.png)

Bubble Sort performed the best on already sorted data, taking approximately 0.20 milliseconds. Insertion Sort was the second fastest at 0.41 milliseconds.

The early termination feature of Bubble Sort allows it to stop when no swaps are required.

Quick Sort performed the worst, taking approximately 594.70 milliseconds. This happened because our implementation selects the last element as the pivot, resulting in unbalanced partitions when the data is already sorted.

## 5. Reverse-Sorted Dataset Analysis

![Reverse Sorted Dataset Performance](reverse_sorted_performance.png)

Merge Sort performed the best on reverse-sorted data, taking approximately 5.84 milliseconds.

Bubble Sort and Insertion Sort performed poorly because reverse-sorted data requires a large number of swaps or movements.

Quick Sort also experienced reduced performance because its pivot selection produced highly unbalanced partitions.

## 6. Theoretical Time Complexity

| Algorithm               | Best Case  | Average Case | Worst Case |
| ----------------------- | ---------- | ------------ | ---------- |
| Bubble Sort (Optimized) | O(n)       | O(n²)        | O(n²)      |
| Selection Sort          | O(n²)      | O(n²)        | O(n²)      |
| Insertion Sort          | O(n)       | O(n²)        | O(n²)      |
| Merge Sort              | O(n log n) | O(n log n)   | O(n log n) |
| Quick Sort              | O(n log n) | O(n log n)   | O(n²)      |

The experimental results are generally consistent with the theoretical time complexities.

## 7. Comparison and Operation Analysis

For datasets containing 5000 elements:

- Selection Sort performed 12,497,500 comparisons regardless of the initial data arrangement.
- Bubble Sort performed only 4,999 comparisons on sorted data and required no swaps.
- Quick Sort performed 74,445 comparisons on random data but 12,497,500 comparisons on sorted data.
- Merge Sort maintained relatively low comparison counts across all three dataset types.

These results demonstrate how the initial arrangement of data affects algorithm performance.

The operation count represents swaps or movements depending on the algorithm. Therefore, operation counts are not directly equivalent across all algorithms.

## 8. Experimental Limitations

- Execution times may vary depending on hardware and system activity.
- Each benchmark was repeated five times using the same input.
- Different random datasets may produce different results.
- Quick Sort performance depends on the pivot selection strategy.
- Swap counts and movement counts measure different types of operations.

## 9. Conclusion

The experiment demonstrates that no single sorting algorithm performs best in every situation.

- Quick Sort was the fastest on random datasets.
- Bubble Sort was the fastest on already sorted datasets.
- Merge Sort was the fastest on reverse-sorted datasets.
- Merge Sort provided consistently efficient performance across all three dataset types.
- Selection Sort maintained quadratic time complexity regardless of input arrangement.

The results demonstrate the importance of selecting an appropriate sorting algorithm based on dataset size, input arrangement, and implementation strategy.

## 10. Complete Benchmark Results

The complete experimental results are available in:

[benchmark_results.csv](benchmark_results.csv)
