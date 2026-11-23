
import csv
import matplotlib.pyplot as plt

# Store benchmark results
results = []

# Read the CSV file
with open("benchmark_results.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        results.append(row)

# Names of sorting algorithms
algorithms = [
    "Bubble Sort",
    "Selection Sort",
    "Insertion Sort",
    "Merge Sort",
    "Quick Sort"
]

# Dataset sizes
sizes = [100, 500, 1000, 2000, 5000]

# Create the graph
for algorithm in algorithms:
    execution_times = []

    for size in sizes:
        for row in results:
            if (
                row["Algorithm"] == algorithm
                and int(row["Dataset Size"]) == size
                and row["Dataset Type"] == "Random"
            ):
                execution_times.append(
                    float(row["Execution Time (ms)"])
                )

    plt.plot(sizes, execution_times, marker="o", label=algorithm)

plt.title("Sorting Algorithm Performance - Random Data")
plt.xlabel("Dataset Size")
plt.ylabel("Average Execution Time (ms)")
plt.legend()
plt.grid(True)

plt.savefig("random_data_performance.png", dpi=300)
plt.show()
