import networkx as nx


class DeliveryGraph:
    """Represents delivery locations and roads as a weighted graph."""

    def __init__(self):
        self.graph = nx.Graph()

    def add_location(self, location):
        """Add a delivery location to the graph."""
        if not location:
            raise ValueError("Location name cannot be empty.")

        self.graph.add_node(location)

    def add_road(self, location1, location2, distance):
        """Add a road between two locations with its distance."""
        if location1 == location2:
            raise ValueError("A road must connect two different locations.")

        if distance <= 0:
            raise ValueError("Road distance must be greater than zero.")

        self.graph.add_edge(
            location1,
            location2,
            weight=float(distance)
        )

    def get_locations(self):
        """Return all delivery locations."""
        return list(self.graph.nodes)

    def get_roads(self):
        """Return all roads and their distances."""
        return list(self.graph.edges(data=True))

    def display_graph(self):
        """Display locations and roads."""
        print("\nDelivery Locations:")
        print(self.get_locations())

        print("\nRoad Connections:")
        for location1, location2, details in self.get_roads():
            print(
                f"{location1} <-> {location2}: "
                f"{details['weight']} km"
            )


if __name__ == "__main__":
    delivery_graph = DeliveryGraph()

    # Add delivery locations
    delivery_graph.add_location("Warehouse")
    delivery_graph.add_location("Location A")
    delivery_graph.add_location("Location B")
    delivery_graph.add_location("Location C")
    delivery_graph.add_location("Location D")

    # Add roads and distances
    delivery_graph.add_road("Warehouse", "Location A", 4)
    delivery_graph.add_road("Warehouse", "Location B", 6)
    delivery_graph.add_road("Location A", "Location B", 2)
    delivery_graph.add_road("Location A", "Location C", 5)
    delivery_graph.add_road("Location B", "Location C", 1)
    delivery_graph.add_road("Location C", "Location D", 3)

    # Display graph information
    delivery_graph.display_graph()