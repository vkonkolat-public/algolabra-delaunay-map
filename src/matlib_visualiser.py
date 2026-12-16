import matplotlib.pyplot as plt
import random

if __package__:
    from .konkomesh import KonkoMesh
else:
    from konkomesh import KonkoMesh


# Creates a set of test points, later to be integrated to testing framework.
def create_test_points(num_points: int, width: int, height: int) -> list[tuple[float, float]]:
    points = []
    for _ in range(num_points):
        x = random.uniform(0, width)
        y = random.uniform(0, height)
        points.append((x, y))
    return points

# Turns a KonkoMesh into a visualisation using matplotlib. As in it opens a new window with the visualisation. 
# This is a dev aid and visual tool, not part of the actual algorithm.
def matlib_visualisation(mesh: KonkoMesh) -> None:
    # Plot the points and triangles with matplotlib as dev aid 
    plt.figure()
    for triangle in mesh.get_triangles():
        vertices = [mesh.get_vertices()[i] for i in triangle]
        x_coords = [vertex[0] for vertex in vertices]
        y_coords = [vertex[1] for vertex in vertices]
        plt.fill(x_coords, y_coords, alpha=0.5, edgecolor='black')
    for vertex in mesh.get_vertices():
        plt.plot(vertex[0], vertex[1], 'o')
    plt.show()
    return

def matlib_mst_visualisation(mesh: KonkoMesh) -> None:
    plt.figure()
    for edge in mesh.get_edges():
        u, v = edge
        x_coords = [mesh.get_vertices()[u][0], mesh.get_vertices()[v][0]]
        y_coords = [mesh.get_vertices()[u][1], mesh.get_vertices()[v][1]]
        plt.plot(x_coords, y_coords, 'b-')
    for vertex in mesh.get_vertices():
        plt.plot(vertex[0], vertex[1], 'ro')
    plt.show()
    return

def matlib_mst_visualisation_no_freeze(mesh: KonkoMesh) -> None:
    plt.figure()
    for edge in mesh.get_edges():
        u, v = edge
        x_coords = [mesh.get_vertices()[u][0], mesh.get_vertices()[v][0]]
        y_coords = [mesh.get_vertices()[u][1], mesh.get_vertices()[v][1]]
        plt.plot(x_coords, y_coords, 'b-')
    for vertex in mesh.get_vertices():
        plt.plot(vertex[0], vertex[1], 'ro')
    plt.show()
    return

if __name__ == "__main__": # pragma: no cover

    test_points = create_test_points(6, 1000, 1000)
    mesh = KonkoMesh(test_points)
    mesh.add_triangle((0, 1, 2))
    mesh.add_triangle((1, 2, 3))
    mesh.add_triangle((2, 3, 4))
    mesh.add_triangle((3, 4, 5))

    print(mesh)
    matlib_visualisation(mesh)