
import random
import time
import heapq


def generate_graph(number_of_locations):
    graph = {i: [] for i in range(number_of_locations)}

    random.seed(42)

    # Create a connected graph
    for i in range(number_of_locations - 1):
        distance = random.randint(1, 20)

        graph[i].append((i + 1, distance))
        graph[i + 1].append((i, distance))

    # Add additional roads
    for _ in range(number_of_locations * 4):
        start = random.randint(0, number_of_locations - 1)
        end = random.randint(0, number_of_locations - 1)

        if start != end:
            distance = random.randint(1, 20)

            graph[start].append((end, distance))
            graph[end].append((start, distance))

    return graph


def dijkstra_basic(graph, source):
    distances = {node: float("inf") for node in graph}
    distances[source] = 0

    visited = set()

    while len(visited) < len(graph):
        current = None
        minimum_distance = float("inf")

        for node in graph:
            if node not in visited and distances[node] < minimum_distance:
                minimum_distance = distances[node]
                current = node

        if current is None:
            break

        visited.add(current)

        for neighbor, weight in graph[current]:
            new_distance = distances[current] + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance

    return distances


def dijkstra_heap(graph, source):
    distances = {node: float("inf") for node in graph}
    distances[source] = 0

    priority_queue = [(0, source)]

    while priority_queue:
        current_distance, current = heapq.heappop(priority_queue)

        if current_distance > distances[current]:
            continue

        for neighbor, weight in graph[current]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    return distances


def benchmark_algorithms():
    graph_sizes = [100, 500, 1000]

    print("\n====================================")
    print(" SMART DELIVERY ROUTE OPTIMIZATION")
    print(" PERFORMANCE BENCHMARK")
    print("====================================")

    for size in graph_sizes:
        graph = generate_graph(size)

        print(f"\nGraph size: {size} locations")

        start_time = time.perf_counter()
        basic_result = dijkstra_basic(graph, 0)
        basic_time = time.perf_counter() - start_time

        start_time = time.perf_counter()
        heap_result = dijkstra_heap(graph, 0)
        heap_time = time.perf_counter() - start_time

        print(f"Basic Dijkstra: {basic_time:.6f} seconds")
        print(f"Heap Dijkstra:  {heap_time:.6f} seconds")

        if basic_result == heap_result:
            print("Result: Both algorithms give the same distances.")
        else:
            print("Result: Distance mismatch!")

        if heap_time > 0:
            speedup = basic_time / heap_time
            print(f"Heap speedup: {speedup:.2f}x")


if __name__ == "__main__":
    benchmark_algorithms()

