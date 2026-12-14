# Combine and refactor with original visualiser later

import matplotlib.pyplot as plt
import random
from bowyer_watson import bowyer_watson
from matlib_visualiser import create_test_points
from konkomesh import KonkoMesh
from konkovoronoi import KonkoVoronoi


# Creates a test voronoi object
# Look into integrating the whole triangulation --> voronoi as integration test
def create_test_voronoi(num_points: int) -> KonkoVoronoi:
    random_points = create_test_points(num_points, 1000, 1000)
    mesh = bowyer_watson(random_points)
    my_voronoi = KonkoVoronoi(mesh)
    return my_voronoi

# Visualises a proper Konkovoronoi object using matplot lib.
def matlib_voronoi_visualisation(voronoi: KonkoVoronoi) -> None:
    plt.figure()
    for vertex in voronoi.voronoi_vertices:
        print(f"voronoi vertex: {vertex}")
        x, y = vertex
        plt.plot(x, y, 'ro')
    # for edge in voronoi.interior_edges:
    #     ui, vi = edge
    #     u = voronoi.voronoi_vertices[ui]
    #     v = voronoi.voronoi_vertices[vi]
    #     plt.plot([u[0], v[0]], [u[1], v[1]], 'b-')
    plt.show()

if __name__ == "__main__":
    voronoi = create_test_voronoi(20)
    matlib_voronoi_visualisation(voronoi)