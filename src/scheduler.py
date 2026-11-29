from graph import DeliveryGraph
from algorithms import find_shortest_route


def schedule_deliveries(delivery_graph, warehouse, deliveries):
    """Create a greedy delivery schedule."""

    scheduled_deliveries = []

    for delivery in deliveries:
        destination = delivery["destination"]
        priority = delivery["priority"]

        route, distance, error = find_shortest_route(
            delivery_graph,
            warehouse,
            destination
        )

        if error:
            print(f"Skipping {destination}: {error}")
            continue

        scheduled_deliveries.append({
            "destination": destination,
            "priority": priority,
            "distance": distance,
            "route": route
        })

    # Greedy strategy:
    # 1. Higher priority deliveries first
    # 2. Shorter distance first when priorities are equal
    scheduled_deliveries.sort(
        key=lambda delivery: (
            -delivery["priority"],
            delivery["distance"]
        )
    )

    return scheduled_deliveries


if __name__ == "__main__":
    delivery_graph = DeliveryGraph()

    # Create delivery locations
    locations = [
        "Warehouse",
        "Location A",
        "Location B",
        "Location C",
        "Location D"
    ]

    for location in locations:
        delivery_graph.add_location(location)

    # Create roads
    delivery_graph.add_road("Warehouse", "Location A", 4)
    delivery_graph.add_road("Warehouse", "Location B", 6)
    delivery_graph.add_road("Location A", "Location B", 2)
    delivery_graph.add_road("Location A", "Location C", 5)
    delivery_graph.add_road("Location B", "Location C", 1)
    delivery_graph.add_road("Location C", "Location D", 3)

    # Delivery data
    deliveries = [
        {"destination": "Location A", "priority": 2},
        {"destination": "Location B", "priority": 3},
        {"destination": "Location C", "priority": 1},
        {"destination": "Location D", "priority": 3}
    ]

    # Generate delivery schedule
    schedule = schedule_deliveries(
        delivery_graph,
        "Warehouse",
        deliveries
    )

    print("\n--- Greedy Delivery Schedule ---")

    for number, delivery in enumerate(schedule, start=1):
        print(f"\nDelivery {number}")
        print("Destination:", delivery["destination"])
        print("Priority:", delivery["priority"])
        print("Distance:", delivery["distance"], "km")
        print("Route:", " -> ".join(delivery["route"]))