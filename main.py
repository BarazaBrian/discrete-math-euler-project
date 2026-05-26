import random
from collections import defaultdict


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


if __name__ == "__main__":
    main()