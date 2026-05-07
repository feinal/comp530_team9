# Credit: G (path highlight and scenario compare); A (module cleanup and integration header).
# Integrated from: COMP530-Highlight.py → visualizer_G.py
# Role: Matplotlib helper functions for path highlighting and side-by-side scenario comparison.

from __future__ import annotations

from typing import Dict, Iterable, List, Optional, Tuple

import matplotlib.pyplot as plt
import networkx as nx

Edge = Tuple[str, str]
Pos = Dict[str, Tuple[float, float]]


def build_graph(edge_list: Iterable[Edge]) -> nx.Graph:
    """Build an undirected graph from edge tuples."""
    graph = nx.Graph()
    graph.add_edges_from(edge_list)
    return graph


def highlight_active_elements(
    edge_list: Iterable[Edge],
    active_edges: Iterable[Edge],
    pos: Optional[Pos] = None,
) -> Pos:
    """
    Draw a graph with active edges highlighted.

    Inactive edges are gray and semi-transparent; active edges are red and thicker.
    Returns the node position dictionary so callers can reuse a stable layout.
    """
    graph = build_graph(edge_list)
    active = list(active_edges)
    if pos is None:
        pos = nx.spring_layout(graph, seed=42)

    inactive_edges = [edge for edge in graph.edges() if edge not in active]

    plt.figure(figsize=(7, 5))
    nx.draw_networkx_nodes(graph, pos, node_color="lightblue")
    nx.draw_networkx_edges(graph, pos, edgelist=inactive_edges, edge_color="gray", alpha=0.4)
    nx.draw_networkx_edges(graph, pos, edgelist=active, edge_color="red", width=2)
    nx.draw_networkx_labels(graph, pos)
    plt.title("Highlighted Path")
    plt.axis("off")
    plt.show()

    return pos


def compare_scenarios_visual(edges_a: Iterable[Edge], edges_b: Iterable[Edge]) -> None:
    """
    Render two scenarios side-by-side using a shared spring layout.
    """
    graph_a = build_graph(edges_a)
    graph_b = build_graph(edges_b)
    pos = nx.spring_layout(nx.compose(graph_a, graph_b), seed=42)

    plt.figure(figsize=(10, 4))
    plt.subplot(121)
    nx.draw(graph_a, pos, with_labels=True, node_color="lightblue")
    plt.title("Scenario A")

    plt.subplot(122)
    nx.draw(graph_b, pos, with_labels=True, node_color="lightblue")
    plt.title("Scenario B")

    plt.tight_layout()
    plt.show()


__all__: List[str] = [
    "build_graph",
    "highlight_active_elements",
    "compare_scenarios_visual",
]
