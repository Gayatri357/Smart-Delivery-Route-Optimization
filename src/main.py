
from visualization import visualize_delivery_graph

from graph import DeliveryGraph
from algorithms import find_shortest_route
from scheduler import schedule_deliveries


def create_delivery_graph():
    delivery_graph = DeliveryGraph()

    locations = [
        "Warehouse",
        "Location A",
        "Location B",
        "Location C",
        "Location D"
    ]

    for location in locations:
        delivery_graph.add_location(location)

    roads = [
        ("Warehouse", "Location A", 4),
        ("Warehouse", "Location B", 6),
        ("Location A", "Location B", 2),
        ("Location A", "Location C", 5),
        ("Location B", "Location C", 1),
        ("Location C", "Location D", 3)
    ]

    for start, end, distance in roads:
        delivery_graph.add_road(start, end, distance)

    return delivery_graph


def display_shortest_route(delivery_graph):
    print("\n--- SHORTEST ROUTE ---")

    source = input("Enter starting location: ")
    destination = input("Enter destination: ")

    route, distance, error = find_shortest_route(
        delivery_graph, source, destination
    )

    if error:
        print(error)
    else:
        print("Shortest Route:", " -> ".join(route))
        print("Total Distance:", distance, "km")


def display_delivery_schedule(delivery_graph):
    print("\n--- DELIVERY SCHEDULE ---")

    warehouse = "Warehouse"

    deliveries = [
        {"destination": "Location A", "priority": 2},
        {"destination": "Location B", "priority": 3},
        {"destination": "Location C", "priority": 1},
        {"destination": "Location D", "priority": 3}
    ]

    scheduled_deliveries = schedule_deliveries(
        delivery_graph, warehouse, deliveries
    )

    for number, delivery in enumerate(scheduled_deliveries, start=1):
        print(f"\nDelivery {number}")
        print("Destination:", delivery["destination"])
        print("Priority:", delivery["priority"])
        print("Distance:", delivery["distance"], "km")
        print("Route:", " -> ".join(delivery["route"]))


def main():
    delivery_graph = create_delivery_graph()

    while True:
        print("\n================================")
        print(" SMART DELIVERY ROUTE OPTIMIZER")
        print("================================")
        print("1. Display Graph")
        print("2. Find Shortest Route")
        print("3. Schedule Deliveries")
        print("4. Visualize Delivery Graph")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            delivery_graph.display_graph()

        elif choice == "2":
            display_shortest_route(delivery_graph)

        elif choice == "3":
            display_delivery_schedule(delivery_graph)

        elif choice == "4":
            visualize_delivery_graph()

        elif choice == "5":
            print("Thank you for using Smart Delivery Route Optimizer!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

