if __package__:
    from .triangulate import is_counterclockwise
else: # pragma: no cover
    from triangulate import is_counterclockwise

# KonkoMesh class is for representing a mesh of triangles, edges, and vertices in 2D space.
# Doesn't innately enforce delaunay triangulation, it's just a data structure
# Meaning the functionality allows for adding overlapping triangles, lone points and so on

class KonkoMesh:
    def __init__(self, points: list[tuple[float, float]]):
        self.vertices = [] 
        for point in points:
            self.add_vertex(point)
        self.edges: list[tuple[int, int]] = [] 
        self.triangles = [] 
        pass
    
    def add_vertex(self, vertex: tuple[float, float]) -> None:
        self.vertices.append(vertex)

    def get_vertices(self) -> list[tuple[float, float]]:
        return self.vertices

    def set_vertices(self, vertices: list[tuple[float, float]]) -> None:
        self.vertices = vertices

    def add_edge(self, edge: tuple[int, int]) -> None:
        self.edges.append(edge)

    def get_edges(self) -> list[tuple[int, int]]:
        return self.edges

    def set_edges(self, edges: list[tuple[int, int]]) -> None:
        self.edges = edges

    def get_edge_length(self, edge: tuple[int, int]) -> float:
        u, v = edge
        x1, y1 = self.vertices[u]
        x2, y2 = self.vertices[v]
        length = ((x2 - x1)**2 + (y2 - y1)**2)**0.5
        return length

    def add_triangle(self, triangle: tuple[int, int, int]) -> None:
        self.triangles.append(triangle)
        self.add_edge((triangle[0], triangle[1]))
        self.add_edge((triangle[1], triangle[2]))
        self.add_edge((triangle[2], triangle[0]))
    
    # EXPERIMENTAL
    def add_counterclockwise_triangle(self, triangle: tuple[int, int, int]) -> None:
        # Check if the triangle is counterclockwise, if not, reverse it
        if not self.is_counterclockwise(triangle):
            triangle = (triangle[0], triangle[2], triangle[1])
        self.add_triangle(triangle)

    def get_triangles(self) -> list[tuple[int, int, int]]:
        return self.triangles

    def set_triangles(self, triangles: list[tuple[int, int, int]]) -> None:
        for triangle in triangles:
            self.add_triangle(triangles)

    def __str__(self) -> str:
        return f"Vertices: {self.vertices}\nEdges: {self.edges}\nTriangles: {self.triangles}"