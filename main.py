import random
from collections import defaultdict, deque

# GRAPH GENERATION

def generate_random_simple_graph(n=10, edge_probability=0.4):

    adjacency_list = defaultdict(set)
    edges = []

    for u in range(n):
        for v in range(u + 1, n):

            if random.random() < edge_probability:
                adjacency_list[u].add(v)
                adjacency_list[v].add(u)
                edges.append((u, v))

    return dict(adjacency_list), edges
# CONNECTIVITY CHECK USING BFS

def is_connected(adjacency_list, n=10):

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

# EULER CIRCUIT CHECK

def has_euler_circuit(adjacency_list, n=10):

    for v in range(n):

        degree = len(adjacency_list.get(v, []))

        if degree % 2 != 0:
            return False

    return True

# FIND EULER CIRCUIT

def find_euler_circuit(adjacency_list, n=10):

    adj = {v: list(neighbours) for v, neighbours in adjacency_list.items()}

    for v in range(n):
        if v not in adj:
            adj[v] = []

    start = next((v for v in range(n) if adj[v]), None)

    if start is None:
        return None

    stack = [start]
    circuit = []

    while stack:

        v = stack[-1]

        if adj[v]:

            u = adj[v].pop()
            adj[u].remove(v)

            stack.append(u)

        else:
            circuit.append(stack.pop())

    circuit.reverse()

    total_edges = sum(len(neighbours) for neighbours in adjacency_list.values()) // 2

    if len(circuit) != total_edges + 1:
        return None

    return circuit

# PROBABILITY ESTIMATION

def estimate_euler_probability(num_simulations=10000, n=10, edge_probability=0.4):

    connected_count = 0
    euler_count = 0

    for _ in range(num_simulations):

        adj, _ = generate_random_simple_graph(n, edge_probability)

        if is_connected(adj, n):

            connected_count += 1

            if has_euler_circuit(adj, n):
                euler_count += 1

    probability = euler_count / connected_count if connected_count > 0 else 0

    return connected_count, euler_count, probability



# MAIN PROGRAM

def main():

    print("=" * 50)
    print(" RANDOM GRAPH GENERATOR ")
    print("=" * 50)

    adj, edges = generate_random_simple_graph()

    print("\nVertices:")
    print(list(range(10)))

    print("\nEdges:")
    print(edges)

    connected = is_connected(adj)

    print("\nConnected Graph:")
    print(connected)

    euler = has_euler_circuit(adj)

    print("\nHas Euler Circuit:")
    print(euler)

    if euler:

        circuit = find_euler_circuit(adj)

        print("\nEuler Circuit:")
        print(circuit)

    else:
        print("\nNo Euler Circuit Found")

    print("\nRunning probability simulation...")

    connected_count, euler_count, probability = estimate_euler_probability()

    print("\nConnected Graphs:", connected_count)
    print("Eulerian Graphs:", euler_count)
    print("Estimated Probability:", probability)


if __name__ == "__main__":
    main()