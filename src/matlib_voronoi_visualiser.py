# Combine and refactor with original visualiser later

VISUAL_BOUNDARY = (-200, 1200, -200, 1200)  # (min_x, max_x, min_y, max_y)
POINT_BOUNDARY = (0, 1000, 0, 1000)  

TEST_POINT_RANGE = (1000, 1000)  # width, height
RAY_LENGTH = 2000  # 

import matplotlib.pyplot as plt
import random
from bowyer_watson import bowyer_watson
from matlib_visualiser import create_test_points
from konkomesh import KonkoMesh
from konkovoronoi import KonkoVoronoi


# Creates a test voronoi object
# Look into integrating the whole triangulation --> voronoi as integration test
def create_test_voronoi_integration(num_points: int) -> KonkoVoronoi:
    random_points = create_test_points(num_points, TEST_POINT_RANGE[0], TEST_POINT_RANGE[1])
    mesh = bowyer_watson(random_points)
    my_voronoi = KonkoVoronoi(mesh)
    return my_voronoi

# Visualises a proper Konkovoronoi object using matplot lib.
def matlib_voronoi_visualisation(voronoi: KonkoVoronoi) -> None:
    plt.figure()
    plt.xlim(VISUAL_BOUNDARY[0], VISUAL_BOUNDARY[1])
    plt.ylim(VISUAL_BOUNDARY[2], VISUAL_BOUNDARY[3])

    for vertex in voronoi.voronoi_vertices:
        print(f"voronoi vertex: {vertex}")
        x, y = vertex
        plt.plot(x, y, 'ro')

    for edge in voronoi.interior_edges:
        u, v = edge
        plt.plot([u[0], v[0]], [u[1], v[1]], 'b-')

    for external_edge in voronoi.boundary_rays:
        circumcenter, direction_vector = external_edge
        ray_length = RAY_LENGTH 
        end_point = (circumcenter[0] + direction_vector[0] * ray_length,
                     circumcenter[1] + direction_vector[1] * ray_length)
        plt.plot([circumcenter[0], end_point[0]], [circumcenter[1], end_point[1]], 'g--')

    # TODO Come up with a way to color the areas in voronoi cells

    plt.show()

if __name__ == "__main__":
    voronoi = create_test_voronoi_integration(160)
    matlib_voronoi_visualisation(voronoi)