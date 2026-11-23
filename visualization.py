
import csv
import matplotlib.pyplot as plt

# Read benchmark results
results = []

with open("benchmark_results.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        results.append(row)

# Sorting algorithms
algorithms = [
    "Bubble Sort",
    "Selection Sort",
    "Insertion Sort",
    "Merge Sort",
    "Quick Sort"
]

# Dataset sizes
sizes = [100, 500, 1000, 2000, 5000]

# Dataset types and corresponding filenames
datasets = [
    ("Random", "random_data_performance.png"),
    ("Sorted", "sorted_data_performance.png"),
    ("Reverse Sorted", "reverse_sorted_performance.png")
]

# Generate one graph for each dataset type
for dataset_type, filename in datasets:

    plt.figure(figsize=(10, 6))

    for algorithm in algorithms:
        execution_times = []

        for size in sizes:
            for row in results:
                if (
                    row["Algorithm"] == algorithm
                    and int(row["Dataset Size"]) == size
                    and row["Dataset Type"] == dataset_type
                ):
                    execution_times.append(
                        float(row["Execution Time (ms)"])
                    )

        plt.plot(
            sizes,
            execution_times,
            marker="o",
            label=algorithm
        )

    plt.title(
        "Sorting Algorithm Performance - " + dataset_type + " Data"
    )
    plt.xlabel("Dataset Size")
    plt.ylabel("Average Execution Time (ms)")
    plt.legend()
    plt.grid(True)

    plt.savefig(filename, dpi=300, bbox_inches="tight")
    print("Graph saved:", filename)

    plt.close()

print("\nAll three performance graphs generated successfully!")
