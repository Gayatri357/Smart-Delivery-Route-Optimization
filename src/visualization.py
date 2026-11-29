
import matplotlib.pyplot as plt


def visualize_delivery_graph():
    # Locations in the delivery network
    locations = {
        "Warehouse": (0, 2),
        "Location A": (2, 3),
        "Location B": (2, 1),
        "Location C": (4, 2),
        "Location D": (6, 2)
    }

    # Roads and their distances
    roads = [
        ("Warehouse", "Location A", 4),
        ("Warehouse", "Location B", 6),
        ("Location A", "Location B", 2),
        ("Location A", "Location C", 5),
        ("Location B", "Location C", 1),
        ("Location C", "Location D", 3)
    ]

    # Create the graph window
    plt.figure(figsize=(10, 6))

    # Draw roads
    for start, end, distance in roads:
        x1, y1 = locations[start]
        x2, y2 = locations[end]

        plt.plot(
            [x1, x2],
            [y1, y2],
            linewidth=2
        )

        # Display distance on each road
        middle_x = (x1 + x2) / 2
        middle_y = (y1 + y2) / 2

        plt.text(
            middle_x,
            middle_y,
            f"{distance} km",
            fontsize=10,
            ha="center",
            va="center",
            bbox=dict(facecolor="white", edgecolor="none")
        )

    # Draw delivery locations
    for name, position in locations.items():
        x, y = position

        plt.scatter(
            x,
            y,
            s=500,
            zorder=3
        )

        plt.text(
            x,
            y - 0.25,
            name,
            fontsize=10,
            ha="center",
            fontweight="bold"
        )

    plt.title("Smart Delivery Route Optimization - Road Network")
    plt.xlabel("Location X")
    plt.ylabel("Location Y")

    plt.grid(True, linestyle="--", alpha=0.4)
    plt.axis("equal")
    plt.tight_layout()

    # Save graph image
    plt.savefig(
        "outputs/delivery_graph.png",
        dpi=300
    )

    # Display graph
    plt.show()


if __name__ == "__main__":
    visualize_delivery_graph()
