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
        # indexes of voronoi vertices
        self.interior_edges = []
        # one vertex and direction vector
        self.exterior_edges = []


        self._calculate_voronoi_vertices()

        self._canonical_d_edges = {self._get_canonical_edge(u, v) for u, v in self._d_edges} # This needs to be a set

        self._map_from_canonical_d_edges_to_triangles = {}

    def calculate_circumcircle(self, triangle: tuple[int, int, int]):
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

        print()
        print(f"circumcenter: ({center_x}, {center_y})")
        print(f"radius: {((center_x - ax)**2 + (center_y - ay)**2)**0.5}")
        return (center_x, center_y)

    def _calculate_voronoi_vertices(self):
        for triangle in self._d_triangles:
            try:
                circumcenter = self.calculate_circumcircle(triangle)
            except ValueError:
                print(f"Degenerate triangle: {triangle}")
                continue
            self.voronoi_vertices.append(circumcenter)

    def _get_canonical_edge(self, u: tuple[float, float], v: tuple[float, float]) -> tuple[tuple[float, float], tuple[float, float]]:
        return tuple(sorted((u, v)))



