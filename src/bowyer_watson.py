# Modeled after the sources cited and the pseudocode on Wikipedia: https://en.wikipedia.org/wiki/Bowyer%E2%80%93Watson_algorithm

if __package__:
    from . import triangulate
    from .konkomesh import KonkoMesh
    from . import matlib_visualiser
else: # pragma: no cover
    import triangulate
    from konkomesh import KonkoMesh
    import matlib_visualiser

# Returns a Konkomesh object containing a triangle that is considerably larger than the given point area
# Simulates an infinitely large triangle
def set_up_super_triangle_mesh(points: list[tuple[float, float]]):

    # Find the bounding box of the points
    min_x = min(point[0] for point in points)
    max_x = max(point[0] for point in points)
    min_y = min(point[1] for point in points)
    max_y = max(point[1] for point in points)

    # Calculate the size of the bounding box
    dx = max_x - min_x
    dy = max_y - min_y
    delta_max = max(dx, dy, 1)

    # Create a super triangle that includes all the points
    p1 = (min_x - 10000 * delta_max, min_y - 10000 * delta_max)
    p2 = (max_x + 10000 * delta_max, min_y - 10000 * delta_max)
    p3 = ((min_x + max_x) / 2, max_y + 10000 * delta_max)

    super_mesh = KonkoMesh([p1, p2, p3])
    super_mesh.add_triangle((0, 1, 2))
    return super_mesh


def add_single_point_to_mesh(mesh: KonkoMesh, point: tuple[float, float]) -> None:
    mesh.add_vertex(point)
    point_index = len(mesh.get_vertices()) - 1

    # Step 1: Find all triangles that are no longer valid due to the insertion of the new point
    bad_triangles = []
    for triangle in mesh.get_triangles():
        A = mesh.get_vertices()[triangle[0]]
        B = mesh.get_vertices()[triangle[1]]
        C = mesh.get_vertices()[triangle[2]]
        if triangulate.get_orientation(A, B, C) < 0:
            B, C = C, B
        if triangulate.is_point_in_circumcircle(A, B, C, point):
            bad_triangles.append(triangle)

    # Step 2: Find the boundary of the polygonal hole
    # All the removed triangles must share edges so the edges that are seen only once are hole edges
    edge_counts = {}
    for triangle in bad_triangles:
        edges = [
            (triangle[0], triangle[1]),
            (triangle[1], triangle[2]),
            (triangle[2], triangle[0])
        ]
        for edge in edges:
            canonical_edge = tuple(sorted(edge))
            edge_counts[canonical_edge] = edge_counts.get(canonical_edge, 0) + 1

    polygon = [edge for edge, count in edge_counts.items() if count == 1]

    # Step 3: Remove the bad triangles from the mesh
    for triangle in bad_triangles:
        mesh.triangles.remove(triangle)

    # Step 4: Re-triangulate the polygonal hole
    for edge in polygon:
        new_triangle = (edge[0], edge[1], point_index)
        mesh.add_triangle(new_triangle)

def bowyer_watson(points: list[tuple[float, float]]) -> KonkoMesh:
    if points is None:
        raise ValueError("At least three points are required for triangulation.")
    # CRUCIAL: list(set(points)) causes a huge fuckup in the triangulation, a hack to remnove duplicates is needed
    points = list(dict.fromkeys(points))
    if len(points) < 3:
        raise ValueError("At least three points are required for triangulation.")

    mesh = set_up_super_triangle_mesh(points)

    # Step 1: Add each point to the mesh
    for point in points:
        add_single_point_to_mesh(mesh, point)

    # Step 2: Remove triangles that contain vertices of the super triangle
    # Current iteration of KonkoMesh shoots itself in the foot by not having a sensible way to remove triangles
    # which are stored in a list    
    super_triangle_indices = {0, 1, 2}
    triangles = [
        tuple(v - 3 if v >= 3 else v for v in triangle)
        for triangle in mesh.get_triangles()
        if not any(v in super_triangle_indices for v in triangle)
    ]

    # step 3: Remove the vertices of the super triangle and reindex the triangles
    mesh.vertices = list(points)
    mesh.triangles = triangles
    mesh.edges = []
    for triangle in triangles:
        mesh.add_edge((triangle[0], triangle[1]))
        mesh.add_edge((triangle[1], triangle[2]))
        mesh.add_edge((triangle[2], triangle[0]))

    return mesh

def main() -> None:
    import time
    # visualisation test case
    # As of 2026-11-21 produces a stable triangulation for 10 points without visual glitches and no crashes.
    # No stress tetsts for perverse behaviour done yet, DEPR_NOTE: maybe 1000 points looking for abnormal exit
    # 2026-12-03 Worked up to 1000 points and 5000 points with noticeable performance drop due to no optimisation
    # The vertices and amount of triangles follow the n points, 2n triangles rule
    # 100........ 1600
    # Triangulation took 0.0200 s
    # Triangulation took 0.0777 s
    # Triangulation took 0.3202 s
    # Triangulation took 1.2311 s
    # Triangulation took 5.1191 s
    # Algorithm will stay as n^2 efficiency unfortunately.

    start_time = time.perf_counter()
    random_points = matlib_visualiser.create_test_points(200, 1000, 1000)
    mesh = bowyer_watson(random_points)
    end_time = time.perf_counter()

    print(f"Triangulation took {end_time - start_time:.4f} s")
    matlib_visualiser.matlib_visualisation(mesh)

if __name__ == "__main__": # pragma: no cover
    main()
