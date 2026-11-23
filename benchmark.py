
import time

def benchmark_algorithm(algorithm, numbers):
    execution_times = []
    repetitions = 5

    for i in range(repetitions):
        start_time = time.perf_counter()

        sorted_numbers, comparisons, operations = algorithm(numbers)

        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000
        execution_times.append(execution_time)

    average_time = sum(execution_times) / repetitions

    return sorted_numbers, average_time, comparisons, operations
