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
    dx = abs(max_x - min_x)
    dy = abs(max_y - min_y)
    delta_max = max(dx, dy, 1)

    # Create a super triangle that includes all the points
    p1 = (min_x - 10 * delta_max, min_y - 10 * delta_max)
    p2 = (max_x + 10 * delta_max, min_y - 10 * delta_max)
    p3 = ((min_x + max_x)/2, max_y + 10 * delta_max)

    super_mesh = KonkoMesh([p1, p2, p3])
    super_mesh.add_triangle((0, 1, 2))
    return super_mesh

# Abusing the fact that all the triangle that have to be removed share edges, finds a triangle that is to be removed,
# then starts crawling through triangles that share edges with it
# TODO: Currently completely inefficient due to underlying data structure problems
def intelligently_remove_bad_triangles(mesh: Konkomesh, point: tuple[float, float]) -> list[tuple[int, int, int]]:
    # Find a triangle that is no longer valid
    bad_triangles = []
    for triangle in mesh.get_triangles():
        A = mesh.get_vertices()[triangle[0]]
        B = mesh.get_vertices()[triangle[1]]
        C = mesh.get_vertices()[triangle[2]]
        if triangulate.get_orientation(A, B, C) < 0:
            B, C = C, B
        if triangulate.is_point_in_circumcircle(A, B, C, point):
            bad_triangles.append(triangle)
            break

    if not bad_triangles:
        return []

    # Use a set and stack to keep track of triangles, see efficient data structures come into play 
    visited = set()
    stack = [bad_triangles[0]]

    while stack:
        current_triangle = stack.pop()
        if current_triangle in visited:
            continue
        visited.add(current_triangle)

        # Check neighbuoring triangles that share edges with the current triangle
        # Crawl forwards in DFS style
        for edge in [(current_triangle[0], current_triangle[1]),
                     (current_triangle[1], current_triangle[2]),
                     (current_triangle[2], current_triangle[0])]:
            for neighbor in mesh.get_triangles():
                if neighbor == current_triangle:
                    continue
                if edge in [(neighbor[0], neighbor[1]), (neighbor[1], neighbor[2]), (neighbor[2], neighbor[0])]:
                    A = mesh.get_vertices()[neighbor[0]]
                    B = mesh.get_vertices()[neighbor[1]]
                    C = mesh.get_vertices()[neighbor[2]]
                    if triangulate.get_orientation(A, B, C) < 0:
                        B, C = C, B
                    if triangulate.is_point_in_circumcircle(A, B, C, point):
                        stack.append(neighbor)

    return list(visited)

def add_single_point_to_mesh(mesh: KonkoMesh, point: tuple[float, float]) -> None:
    mesh.add_vertex(point)
    point_index = len(mesh.get_vertices()) - 1

    # Step 1: Find all triangles that are no longer valid due to the insertion of the new point
    # bad_triangles = []
    # for triangle in mesh.get_triangles():
    #     A = mesh.get_vertices()[triangle[0]]
    #     B = mesh.get_vertices()[triangle[1]]
    #     C = mesh.get_vertices()[triangle[2]]
    #     if triangulate.get_orientation(A, B, C) < 0:
    #         B, C = C, B
    #     if triangulate.is_point_in_circumcircle(A, B, C, point):
    #         bad_triangles.append(triangle)
    bad_triangles = intelligently_remove_bad_triangles(mesh, point)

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

    # Step 0: Create a super triangle that encompasses all the points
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
    # As of 2026-11-21 produces a stable triangulation for 10 points without visual glitches and no crashes.abs
    # No stress tetsts for perverse behaviour done yet, DEPR_NOTE: maybe 1000 points looking for abnormal exit
    # 2026-12-03 Worked up to 1000 points and 5000 points with noticeable performance drop due to no optimisation
    # The vertices and amount of triangles follow the n points, 2n triangles rule
    # 100........ 1600
    # Triangulation took 0.0200 s
    # Triangulation took 0.0777 s
    # Triangulation took 0.3202 s
    # Triangulation took 1.2311 s
    # Triangulation took 5.1191 s
    # Algoritmin toimii n^2 tasolla

    start_time = time.perf_counter()
    random_points = matlib_visualiser.create_test_points(3200, 1000, 1000)
    mesh = bowyer_watson(random_points)
    end_time = time.perf_counter()

    print(f"Triangulation took {end_time - start_time:.4f} s")
    matlib_visualiser.matlib_visualisation(mesh)

if __name__ == "__main__": # pragma: no cover
    main()
