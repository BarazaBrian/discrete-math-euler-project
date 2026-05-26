"""
Peer Group Summative Project – Discrete Mathematics
Euler Circuit Detection & Probability Estimation

Group Members:
- Baraza Brian
- Kimunilla Zhakata
- Sheriff Sumailla
- Farhaan Khuroolah
"""

import random
from collections import defaultdict, deque


# Generate a random simple undirected graph
def generate_random_simple_graph(n=10, edge_probability=0.4):
    """
    Generates a graph with n vertices.
    Edges are added randomly based on edge_probability.
    """

    adjacency_list = defaultdict(set)
    edges = []

    for u in range(n):
        for v in range(u + 1, n):

            # Avoid duplicate edges and self-loops
            if random.random() < edge_probability:
                adjacency_list[u].add(v)
                adjacency_list[v].add(u)

                edges.append((u, v))

    return dict(adjacency_list), edges


# Check if graph is connected using BFS
def is_connected(adjacency_list, n=10):
    """
    Returns True if every vertex can be reached.
    """

    if n == 0:
        return True

    visited = set()
    queue = deque([0])

    visited.add(0)

    while queue:

        vertex = queue.popleft()

        for neighbour in adjacency_list.get(vertex, []):

            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    return len(visited) == n


# Check whether graph has an Euler circuit
def has_euler_circuit(adjacency_list, n=10):
    """
    A connected graph has an Euler circuit
    if every vertex has even degree.
    """

    for v in range(n):

        degree = len(adjacency_list.get(v, []))

        if degree % 2 != 0:
            return False

    return True


# Find Euler circuit using Hierholzer's Algorithm
def find_euler_circuit(adjacency_list, n=10):
    """
    Returns the Euler circuit if one exists.
    """

    # Create a copy because edges will be removed
    adj = {v: list(neighbours) for v, neighbours in adjacency_list.items()}

    for v in range(n):

        if v not in adj:
            adj[v] = []

    # Start from a vertex with edges
    start = next((v for v in range(n) if adj[v]), None)

    if start is None:
        return None

    stack = [start]
    circuit = []

    while stack:

        v = stack[-1]

        if adj[v]:

            u = adj[v].pop()

            # Remove edge in both directions
            adj[u].remove(v)

            stack.append(u)

        else:
            circuit.append(stack.pop())

    circuit.reverse()

    # Verify that all edges were used
    total_edges = sum(len(neighbours) for neighbours in adjacency_list.values()) // 2

    if len(circuit) != total_edges + 1:
        return None

    return circuit


# Estimate probability using simulation
def estimate_euler_probability(
        num_simulations=100_000,
        n=10,
        edge_probability=0.4
):
    """
    Estimates:

    P(Euler Circuit | Connected Graph)
    """

    connected_count = 0
    euler_count = 0

    for _ in range(num_simulations):

        adj, _ = generate_random_simple_graph(n, edge_probability)

        if is_connected(adj, n):

            connected_count += 1

            if has_euler_circuit(adj, n):
                euler_count += 1

    probability = (
        euler_count / connected_count
        if connected_count > 0
        else 0.0
    )

    return connected_count, euler_count, probability


# Display graph information
def display_graph(adjacency_list, edges, n=10):

    print("\nVertices:")
    print(list(range(n)))

    print("\nEdges:")
    print(edges)

    print("\nDegrees:")

    degrees = {
        v: len(adjacency_list.get(v, []))
        for v in range(n)
    }

    print(degrees)


# Display Euler circuit neatly
def display_circuit(circuit):

    if circuit:

        path = " -> ".join(str(v) for v in circuit)

        print("\nEuler Circuit:")
        print(path)

    else:
        print("\nNo Euler circuit found.")


# Main program
def main():

    print("=" * 55)
    print("EULER CIRCUIT ANALYSER")
    print("=" * 55)

    random.seed(42)

    # PART A — Random graph
    print("\nPART A — RANDOM GRAPH ANALYSIS")
    print("-" * 55)

    attempts = 0

    while True:

        attempts += 1

        adj, edges = generate_random_simple_graph(
            n=10,
            edge_probability=0.5
        )

        connected = is_connected(adj, n=10)

        if connected:
            break

    print(f"\nConnected graph found after {attempts} attempt(s).")

    display_graph(adj, edges)

    euler = has_euler_circuit(adj, n=10)

    print("\nConnected:", connected)
    print("Has Euler Circuit:", euler)

    if euler:

        circuit = find_euler_circuit(adj, n=10)

        display_circuit(circuit)

    else:
        print("\nNot all vertices have even degree.")

    # PART B — Known Eulerian graph
    print("\n\nPART B — EULERIAN GRAPH EXAMPLE")
    print("-" * 55)

    print("\nConstructing cycle graph C10...")

    euler_adj = defaultdict(set)
    euler_edges = []

    n = 10

    for i in range(n):

        j = (i + 1) % n

        euler_adj[i].add(j)
        euler_adj[j].add(i)

        euler_edges.append((i, j))

    euler_adj = dict(euler_adj)

    display_graph(euler_adj, euler_edges)

    circuit = find_euler_circuit(euler_adj, n)

    print("\nConnected:", is_connected(euler_adj, n))
    print("Has Euler Circuit:", has_euler_circuit(euler_adj, n))

    display_circuit(circuit)

    # PART C — Probability estimation
    print("\n\nPART C — PROBABILITY ESTIMATION")
    print("-" * 55)

    print("\nRunning Monte Carlo simulation...")

    connected_count, euler_count, prob = estimate_euler_probability(
        num_simulations=100_000,
        n=10,
        edge_probability=0.4
    )

    print("\nTotal simulations:", 100_000)
    print("Connected graphs:", connected_count)
    print("Eulerian graphs:", euler_count)

    print(f"\nEstimated Probability ≈ {prob:.4f}")
    print(f"Approximate Percentage ≈ {prob * 100:.2f}%")

    print("\n" + "=" * 55)


if __name__ == "__main__":
    main()