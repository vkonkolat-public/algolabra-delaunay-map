from konkomesh import KonkoMesh
from triangulate import is_point_in_circumcircle


# Get the voronoi vertices
# Solve which edges are connectred to which triangles so you can build a connection from every canonical_d_edge to the voronoi vertices
# From every canonical_d_edge build a new voronoi edge that connects two voronoi vertices


class KonkoVoronoi:
    def __init__(self, delaunay: KonkoMesh):
        self._delaunay = delaunay
        self._d_vertices = delaunay.get_vertices()
        self._d_edges = delaunay.get_edges()
        self._d_triangles = delaunay.get_triangles()

        # Same indexes as triangles
        self.voronoi_vertices = []
        # tuple of tuples, coordinates as floats
        self.interior_edges = []
        
        # list of triangles
        self.d_triangles_with_edge_that_has_no_adjacent_triangle = []
        # list of boundary edges
        # self.exterior_edges  = []
        # Boundary ray is point index and normalised direction vector
        self.boundary_rays = []


        self._calculate_voronoi_vertices()

        self._canonical_d_edges = {self._get_canonical_edge(u, v) for u, v in self._d_edges} # This needs to be a set

        self._map_from_canonical_d_edges_to_triangles = {}
        self._map_canonical_edges_to_triangles()

        self._calculate_interior_edges()

        self._calculate_exterior_edges()


    def _calculate_circumcircle(self, triangle: tuple[int, int, int]):
    # Yeah, so, future me said this is going to cause floating point errors, especially when the points are in a sub-integer set or special cases
    # There is a more robust check
    # https://people.eecs.berkeley.edu/~jrs/meshpapers/robnotes.pdf
    # Copied bluntly
        ax, ay = self._d_vertices[triangle[0]]
        bx, by = self._d_vertices[triangle[1]]
        cx, cy = self._d_vertices[triangle[2]]
        # ax, ay = triangle[0]
        # bx, by = triangle[1]
        # cx, cy = triangle[2]
        denominator = 2 * (
            ax * (by - cy)
            + bx * (cy - ay)
            + cx * (ay - by)
        )
        if denominator == 0:
            raise ValueError("Nogot gik fel")

        a_squared = ax**2 + ay**2
        b_squared = bx**2 + by**2
        c_squared = cx**2 + cy**2

        center_x = (
            a_squared * (by - cy)
            + b_squared * (cy - ay)
            + c_squared * (ay - by)
        ) / denominator

        center_y = (
            a_squared * (cx - bx)
            + b_squared * (ax - cx)
            + c_squared * (bx - ax)
        ) / denominator

        # print()   NOTE DEBUG PRINTS
        # print(f"circumcenter: ({center_x}, {center_y})")
        # print(f"radius: {((center_x - ax)**2 + (center_y - ay)**2)**0.5}")
        return (center_x, center_y)

    def _calculate_voronoi_vertices(self):
        for triangle in self._d_triangles:
            try:
                circumcenter = self._calculate_circumcircle(triangle)
            except ValueError:
                print(f"Degenerate triangle: {triangle}")
                continue
            self.voronoi_vertices.append(circumcenter)

    def _get_canonical_edge(self, u: tuple[float, float], v: tuple[float, float]) -> tuple[tuple[float, float], tuple[float, float]]:
        return tuple(sorted((u, v)))

    def _map_canonical_edges_to_triangles(self):
        for triangle in self._d_triangles:
            edges = [
                self._get_canonical_edge(self._d_vertices[triangle[0]], self._d_vertices[triangle[1]]),
                self._get_canonical_edge(self._d_vertices[triangle[1]], self._d_vertices[triangle[2]]),
                self._get_canonical_edge(self._d_vertices[triangle[2]], self._d_vertices[triangle[0]])
            ]
            for edge in edges:
                if edge not in self._map_from_canonical_d_edges_to_triangles:
                    self._map_from_canonical_d_edges_to_triangles[edge] = []
                self._map_from_canonical_d_edges_to_triangles[edge].append(triangle)

    def _calculate_interior_edges(self):
        for edge, triangles in self._map_from_canonical_d_edges_to_triangles.items():
            if len(triangles) == 2:
                t1, t2 = triangles
                v1_index = self._d_triangles.index(t1)
                v2_index = self._d_triangles.index(t2)
                self.interior_edges.append((self.voronoi_vertices[v1_index], self.voronoi_vertices[v2_index]))
            elif len(triangles) == 1:
                t1 = triangles[0]
                v1_index = self._d_triangles.index(t1)
                self.d_triangles_with_edge_that_has_no_adjacent_triangle.append((t1, edge))
            else:
                raise ValueError(f"Edge {edge} is shared by more than two triangles")

    def _calculate_exterior_edges(self):
        for triangle, edge in self.d_triangles_with_edge_that_has_no_adjacent_triangle:
            v1_index = self._d_triangles.index(triangle)
            circumcenter = self.voronoi_vertices[v1_index]

            u, v = edge
            direction_vector = (v[0] - u[0], v[1] - u[1])
            # Changing to perpendicular is simple 90 degree rotation
            normal_vector = (-direction_vector[1], direction_vector[0])
            # TODO: normalising to get unit vector is not strictly reuiqred but is industry standard
            length = (normal_vector[0]**2 + normal_vector[1]**2)**0.5
            if length == 0:
                raise ValueError(f"Edge {edge} has no length")
            normalized_normal_vector = (normal_vector[0] / length, normal_vector[1] / length)

            # TODO: Some of the boundary rays shoot inwards
            # Source told to check is the circumcenter inside the triangle
            # Also, origo problems?

            self.boundary_rays.append((circumcenter, normalized_normal_vector))


if __name__ == "__main__":
    from bowyer_watson import bowyer_watson
    from matlib_visualiser import create_test_points
    import random

    random_points = create_test_points(20, 1000, 1000)
    mesh = bowyer_watson(random_points)
    my_voronoi = KonkoVoronoi(mesh)
    print("Voronoi vertices:", my_voronoi.voronoi_vertices)
    print()
    print("Interior edges:", my_voronoi.interior_edges)
    print()
    for exterior in my_voronoi.boundary_rays:
        print("Exterior edge rays:", exterior)    