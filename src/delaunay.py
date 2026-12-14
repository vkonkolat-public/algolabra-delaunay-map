if __package__:
    from . import bowyer_watson
    from .matlib_visualiser import create_test_points, matlib_visualisation 
else:  # pragma: no cover
    import bowyer_watson
    from matlib_visualiser import create_test_points, matlib_visualisation

import scipy

# Konkomesh triangle is a list tuples of tree ingegers
# need to work through sets

def compare_triangle_sets(
    first_triangles: list[tuple[int, int, int]],
    second_triangles: list[tuple[int, int, int]],
) -> tuple[set[tuple[int, int, int]], set[tuple[int, int, int]]]:


    first = {tuple(sorted(triangle)) for triangle in first_triangles}
    second = {tuple(sorted(triangle)) for triangle in second_triangles}
    return first - second, second - first


def delaunay_triangulation_using_scipy_delaunay(points):

    if len(points) < 3:
        raise ValueError("At least three points are required for triangulation.")

    delaunay_result = scipy.spatial.Delaunay(points)
    triangle_list = [
        # figuring out this little fucker took forever, don't touch
        tuple(int(index) for index in triangle)
        for triangle in delaunay_result.simplices
    ]
    return triangle_list


#########################################
#      FREE RANGE MANUAL TESTING AREA   #
#########################################
def main() -> None:
    points = [(0, 0), (1, 0), (0, 1), (0.5, 0.5), (2, 4), (-2, 6)]
    mesh = bowyer_watson.bowyer_watson(points)
    print("Vertices:", mesh.get_vertices())
    print("Triangles:", mesh.get_triangles())

    other_mesh = delaunay_triangulation_using_scipy_delaunay(mesh.get_vertices())
    print("Triangles from scipy Delaunay:", other_mesh)
    only_in_bowyer_watson, only_in_scipy = compare_triangle_sets(
        mesh.get_triangles(),
        other_mesh,
    )

    print("Triangles only in Bowyer-Watson:", only_in_bowyer_watson)
    print("Triangles only in SciPy:", only_in_scipy)

    print()
    print("Let's get Dangerous, starting heavy duty tests")
    print()

    points = create_test_points(1002, 1000, 1000)
    mesh = bowyer_watson.bowyer_watson(points)
    other_mesh = delaunay_triangulation_using_scipy_delaunay(mesh.get_vertices())
    only_in_bowyer_watson, only_in_scipy = compare_triangle_sets(
        mesh.get_triangles(),
        other_mesh,
    )
    print()
    print("RANDOM Triangles only in Bowyer-Watson:", only_in_bowyer_watson)
    print()
    print("RANDOM Triangles only in SciPy:", only_in_scipy)
    print()

    toosmall_points = create_test_points(2, 1000, 1000)
    try:
        delaunay_triangulation_using_scipy_delaunay(toosmall_points)
    except ValueError as e:
        print("Expected error for too few points in SciPy:", e)

if __name__ == "__main__":
    main()