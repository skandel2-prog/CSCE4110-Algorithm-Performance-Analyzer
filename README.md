Algorithm Performance Analyzer

Course: CSCE 4110 – Algorithms
University: University of North Texas
Semester: Fall 2026
Team 29 – Straw Hat

Team Members:
Sandip Kandel
Biplov Parajuli

Project Overview

The purpose of this project is to compare the performance of five sorting algorithms using different dataset sizes and input conditions. We implemented each sorting algorithm manually in Python without using built-in sorting functions.

We measured execution time, comparisons, and operations to understand how each algorithm performs under different conditions.

Sorting Algorithms

1. Bubble Sort
2. Selection Sort
3. Insertion Sort
4. Merge Sort
5. Quick Sort

Dataset and Methodology

We used datasets containing 100, 500, 1000, 2000, and 5000 elements. Each dataset was tested in three different conditions: random, sorted, and reverse sorted.

We conducted 75 benchmark combinations. Each combination was executed five times to calculate the average execution time, resulting in 375 benchmark executions.

Project Files

algorithms.py – Contains the implementation of all five sorting algorithms.

dataset_generator.py – Generates random, sorted, and reverse sorted datasets.

benchmark.py – Measures execution time, comparisons, and operations.

main.py – Runs the complete performance benchmark.

visualization.py – Generates performance graphs using Matplotlib.

test_algorithms.py – Tests the correctness of each sorting algorithm.

requirements.txt – Contains the required external library.

benchmark_results.csv – Stores the benchmark results.

analysis.md – Contains the detailed analysis of our experimental results.

How to Run the Project

First, clone the repository:

git clone https://github.com/skandel2-prog/CSCE4110-Algorithm-Performance-Analyzer.git

Navigate to the project folder:

cd CSCE4110-Algorithm-Performance-Analyzer

Install the required library:

python -m pip install -r requirements.txt

Run the algorithm tests:

python test_algorithms.py

Run the performance benchmark:

python main.py

Generate the performance graphs:

python visualization.py

Testing and Validation

We tested each sorting algorithm using eight different test cases, including empty lists, single elements, duplicate values, negative numbers, identical values, random lists, sorted lists, and reverse sorted lists.

Total tests: 40
Passed: 40
Failed: 0

All 75 benchmark combinations also produced correct sorting results.

Results and Findings

Quick Sort performed best on large random datasets, while Bubble Sort performed best on already sorted datasets. Insertion Sort also performed well on sorted datasets.

Merge Sort showed the most consistent performance across all three dataset types. Selection Sort performed the same number of comparisons regardless of the initial ordering.

Quick Sort became slower on sorted and reverse sorted datasets because our implementation uses the last element as the pivot.

Performance Graphs

The project generates three performance graphs:

random_data_performance.png

sorted_data_performance.png

reverse_sorted_performance.png

The complete benchmark results are available in benchmark_results.csv, and the detailed performance analysis is available in analysis.md.

Limitations

Execution times may vary depending on the computer and randomly generated data. Operation counts represent swaps or movements depending on the algorithm. Memory usage was not measured in this project.

Running the benchmark and visualization again will replace the existing results and graphs.

Conclusion

Through this project, we learned how dataset size and input ordering affect sorting algorithm performance. We also gained practical experience implementing algorithms, measuring their performance, analyzing experimental results, and comparing them with theoretical time complexity.