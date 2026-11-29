
import re
import matplotlib.pyplot as plt


def read_benchmark_results():
    file_path = "results/benchmark_output.txt"

    with open(file_path, "r", encoding="utf-16") as file:
        content = file.read()

    graph_sizes = []
    basic_times = []
    heap_times = []

    pattern = (
        r"Graph size:\s*(\d+)\s*locations"
        r".*?Basic Dijkstra:\s*([\d.]+)\s*seconds"
        r".*?Heap Dijkstra:\s*([\d.]+)\s*seconds"
    )

    matches = re.findall(pattern, content, re.DOTALL)

    for size, basic_time, heap_time in matches:
        graph_sizes.append(int(size))
        basic_times.append(float(basic_time))
        heap_times.append(float(heap_time))

    return graph_sizes, basic_times, heap_times


def create_performance_chart():
    graph_sizes, basic_times, heap_times = read_benchmark_results()

    if not graph_sizes:
        print("No benchmark results found.")
        print("Please run benchmark.py first.")
        return

    positions = list(range(len(graph_sizes)))
    bar_width = 0.35

    plt.figure(figsize=(10, 6))

    plt.bar(
        [position - bar_width / 2 for position in positions],
        basic_times,
        bar_width,
        label="Basic Dijkstra"
    )

    plt.bar(
        [position + bar_width / 2 for position in positions],
        heap_times,
        bar_width,
        label="Heap Dijkstra"
    )

    plt.xlabel("Number of Locations")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Dijkstra Algorithm Performance Comparison")

    plt.xticks(positions, graph_sizes)
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()

    plt.savefig(
        "outputs/benchmark_comparison.png",
        dpi=300
    )

    print("Performance chart saved successfully.")
    print("File: outputs/benchmark_comparison.png")

    plt.show()


if __name__ == "__main__":
    create_performance_chart()
