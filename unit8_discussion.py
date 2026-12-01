"""Unit 8 Discussion: Breadth-First Search on a Campus Map."""

from collections import deque


def bfs(graph, start):
    """Return the BFS traversal order from the starting node."""
    if start not in graph:
        return []

    # A first-in, first-out queue processes nodes in the order they are discovered.
    queue = deque([start])
    visited = {start}
    traversal_order = []

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        for neighbor in graph[current]:
            if neighbor not in visited:
                # Mark each neighbor when it is queued to prevent duplicate visits.
                # Adding neighbors to the back lets BFS finish the current level
                # before exploring the next. DFS follows one branch before backtracking.
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal_order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # Nodes represent campus buildings. Edges represent two-way walking paths.
    # Each building lists the neighbors that can be reached directly from it.
    graph = {
        "Library": ["Science Hall", "Student Center"],
        "Science Hall": ["Library", "Engineering Lab"],
        "Student Center": ["Library", "Cafeteria", "Gym"],
        "Engineering Lab": ["Science Hall", "Gym"],
        "Cafeteria": ["Student Center"],
        "Gym": ["Student Center", "Engineering Lab"],
    }

    print("\n=== GRAPH STRUCTURE ===")
    for building, neighbors in graph.items():
        print(f"{building}: {', '.join(neighbors)}")

    print("\n=== BFS TRAVERSAL ===")
    start = "Library"

    # BFS visits the Library first, then buildings one path away,
    # followed by buildings two paths away.
    print(f"Original traversal from {start}:")
    print(" -> ".join(bfs(graph, start)))

    # Add a new building one path away from the Library.
    # Store the connection both ways because the walking path is two-way.
    graph["Bookstore"] = ["Library"]
    graph["Library"].append("Bookstore")

    print("\nAdded a two-way path between Library and Bookstore.")
    print(f"Updated traversal from {start}:")
    print(" -> ".join(bfs(graph, start)))

    print("\n=== EDGE CASE TESTS ===")

    # A missing start returns an empty list because traversal cannot begin.
    print("Missing starting building (Parking Garage):", bfs(graph, "Parking Garage"))

    # Starting at an isolated building visits only that building.
    graph["Maintenance Office"] = []
    print("Isolated starting building:", bfs(graph, "Maintenance Office"))


if __name__ == "__main__":
    main()