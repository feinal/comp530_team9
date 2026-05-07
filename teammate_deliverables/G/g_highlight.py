import networkx as nx
import matplotlib.pyplot as plt


def build_graph(edge_list):

    G = nx.Graph()
    G.add_edges_from(edge_list)
    return G


def highlight_active_elements(edge_list, active_edges, pos=None):

    G = build_graph(edge_list)

    if pos is None:
        pos = nx.spring_layout(G, seed=42)

    inactive_edges = [e for e in G.edges() if e not in active_edges]

    plt.figure(figsize=(7,5))

    nx.draw_networkx_nodes(G, pos, node_color="lightblue")

    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=inactive_edges,
        edge_color="gray",
        alpha=0.4
    )

    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=active_edges,
        edge_color="red",
        width=2
    )

    nx.draw_networkx_labels(G, pos)

    plt.title("Highlighted Path")
    plt.axis("off")
    plt.show()

    return pos


def compare_scenarios_visual(edges_a, edges_b):
    
    G1 = build_graph(edges_a)
    G2 = build_graph(edges_b)

    pos = nx.spring_layout(nx.compose(G1, G2), seed=42)

    plt.figure(figsize=(10,4))

    plt.subplot(121)
    nx.draw(G1, pos, with_labels=True, node_color="lightblue")
    plt.title("Scenario A")

    plt.subplot(122)
    nx.draw(G2, pos, with_labels=True, node_color="lightblue")
    plt.title("Scenario B")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":

    edges = [
        ("A","B"),
        ("B","C"),
        ("C","D"),
        ("A","D")
    ]

    active = [
        ("A","B"),
        ("B","C")
    ]

    highlight_active_elements(edges, active)

    edges2 = [
        ("A","B"),
        ("B","C"),
        ("C","D")
    ]

    compare_scenarios_visual(edges, edges2)