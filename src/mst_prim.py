if __package__:
    from .konkomesh import KonkoMesh
    from .bowyer_watson import bowyer_watson
    from .matlib_visualiser import create_test_points, matlib_mst_visualisation
else:  # pragma: no cover
    from konkomesh import KonkoMesh
    from bowyer_watson import bowyer_watson
    from matlib_visualiser import create_test_points, matlib_mst_visualisation


def main() -> None:
    pass

def prim_mst(mesh: KonkoMesh) -> KonkoMesh:
    if mesh is None:
        raise ValueError("Mesh cannot be None.")
    if not mesh.edges:
        raise ValueError("Mesh must have edges to compute MST.")

    # Can this psychobabble be salvaged?
    new_mesh = KonkoMesh(mesh.get_vertices())
    canonised_edge_set = set(tuple(sorted(edge)) for edge in mesh.get_edges())
    sorted_edges = sorted(canonised_edge_set, key=lambda edge: mesh.get_edge_length(edge))
    sorted_edges_plus_length = [(edge, mesh.get_edge_length(edge)) for edge in sorted_edges]

    # Faster to build a graph of connected vertices for faster lookup of all connceted vertices?
    # Running out of time like white rabbit. Node, rabbit whife....
    # print("Sorted edges by length:", sorted_edges) # NOTE DEBUG PRINTING
    mst_edges = []
    connected_vertices = set()

    first_edge = sorted_edges_plus_length[0][0]
    connected_vertices.add(first_edge[0])
    backup_iterator = 0

    # Improvement: remove already added edges from sorted_edges_plus_length to avoid re-evaluating them
    while len(mst_edges) < len(mesh.vertices) - 1:
        potential_new_edges = []
        for edge in sorted_edges_plus_length:
            # backup_iterator += 1  # NOTE BACKUP
            # if backup_iterator > 100000:
            #     print("Too many iterations in Prim's algorithm, possible infinite loop.")
            #     break
            u, v = edge[0]
            length = edge[1]

            # edge is connected to current MST
            if (u not in connected_vertices and v in connected_vertices) or (v not in connected_vertices and u in connected_vertices):
                potential_new_edges.append((edge[0], length))

        # Choose the shortest edge from potential new edges
        if potential_new_edges:
            shortest_edge = min(potential_new_edges, key=lambda x: x[1])
            mst_edges.append(shortest_edge)
            connected_vertices.add(shortest_edge[0][0])
            connected_vertices.add(shortest_edge[0][1])


    for edge in mst_edges:
        new_mesh.add_edge(edge[0])

    return new_mesh


if __name__ == "__main__":
    points = create_test_points(400, 1000, 1000)
    mesh = bowyer_watson(points)
    my_mst = prim_mst(mesh)

    matlib_mst_visualisation(my_mst)