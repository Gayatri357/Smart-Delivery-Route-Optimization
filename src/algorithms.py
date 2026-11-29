import networkx as nx
from graph import DeliveryGraph


def find_shortest_route(delivery_graph, source, destination):
    """Find the shortest route and total distance."""

    graph = delivery_graph.graph

    # Check whether the starting location exists
    if source not in graph:
        return None, None, f"Starting location '{source}' does not exist."

    # Check whether the destination exists
    if destination not in graph:
        return None, None, f"Destination '{destination}' does not exist."

    try:
        # Calculate the shortest route using Dijkstra's algorithm
        route = nx.dijkstra_path(
            graph,
            source=source,
            target=destination,
            weight="weight"
        )

        # Calculate the total route distance
        distance = nx.dijkstra_path_length(
            graph,
            source=source,
            target=destination,
            weight="weight"
        )

        return route, distance, None

    except nx.NetworkXNoPath:
        return None, None, "No route exists between these locations."


if __name__ == "__main__":
    delivery_graph = DeliveryGraph()

    # Add delivery locations
    locations = [
        "Warehouse",
        "Location A",
        "Location B",
        "Location C",
        "Location D"
    ]

    for location in locations:
        delivery_graph.add_location(location)

    # Add roads with distances in kilometers
    delivery_graph.add_road("Warehouse", "Location A", 4)
    delivery_graph.add_road("Warehouse", "Location B", 6)
    delivery_graph.add_road("Location A", "Location B", 2)
    delivery_graph.add_road("Location A", "Location C", 5)
    delivery_graph.add_road("Location B", "Location C", 1)
    delivery_graph.add_road("Location C", "Location D", 3)

    # Find the shortest route
    source = "Warehouse"
    destination = "Location D"

    route, distance, error = find_shortest_route(
        delivery_graph,
        source,
        destination
    )

    print("\n--- Dijkstra Shortest Path Result ---")

    if error:
        print(error)
    else:
        print("Starting Location:", source)
        print("Destination:", destination)
        print("Shortest Route:", " -> ".join(route))
        print("Total Distance:", distance, "km")
        