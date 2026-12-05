"""Console and NetworkX helpers for previewing graphs (shared by main.py and graph_input.py)."""


def print_adjacency_list(adj_list, title="Generated Sample Graph"):
    # A simple text preview of a graph, so we can sanity-check it.
    # 'title' lets this same function label both the random sample graph and a manually entered one.
    print(f"\n{title}")
    print()

    # Go through every city in the order it was created
    for node in sorted(adj_list.keys()):
        # Build up a string of all "(neighbor,weight)" pairs for this city
        edges_text = " ".join(f"({neighbor},{weight})" for neighbor, weight in adj_list[node])
        print(f"{node} -> {edges_text}")

    # Blank line so the console output stays easy to read
    print()


def visualize_graph(adj_list, title="Generated Sample Graph (5 Vertices)"):
    # Try to bring in NetworkX only when we actually need to draw a graph
    try:
        import networkx as nx
    except ImportError:
        # If NetworkX isn't installed, don't crash the whole benchmark, just skip drawing
        print("NetworkX is not installed. Skipping graph visualization.")
        return

    # Build a Directed Graph, since our roads only go one way (i -> j)
    graph = nx.DiGraph()

    # Add every city and every road (with its weight) into the NetworkX graph
    for node, edges in adj_list.items():
        # Make sure every city shows up as a node, even ones with no outgoing roads
        graph.add_node(node)
        for neighbor, weight in edges:
            graph.add_edge(node, neighbor, weight=weight)

    # Use a fixed seed so the layout (where nodes are placed) is reproducible every run
    layout = nx.spring_layout(graph, seed=42)

    plt.figure(figsize=(10, 8))

    # Draw the nodes and edges, with node labels shown
    nx.draw(graph, layout, with_labels=True, node_color="lightblue", node_size=600, arrows=True)

    # Pull out the weight of every edge so we can label them on the drawing
    edge_labels = nx.get_edge_attributes(graph, "weight")
    nx.draw_networkx_edge_labels(graph, layout, edge_labels=edge_labels)

    # 'title' lets this same function label both the random sample graph and a manually entered one
    plt.title(title)
    plt.tight_layout()

    plt.savefig("generated_random_graph.png")
    plt.show()
    plt.close()


# ==========================================
# 4. PLOTTING (The Figures)
# ==========================================
