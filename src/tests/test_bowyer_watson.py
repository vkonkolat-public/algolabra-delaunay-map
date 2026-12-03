from src import bowyer_watson
from matplotlib import pyplot as plt
from unittest.mock import patch
from src.konkomesh import KonkoMesh
st = bowyer_watson.set_up_super_triangle_mesh

# delta_max should be 2 here
def test_super_triangle_set_up():
    points = [(-1, 0), (1, 0), (0, 1)]
    super_triangle = st(points)
    assert isinstance(super_triangle, KonkoMesh)  
    assert super_triangle.get_vertices() == [(-21, -20), (21, -20), (0.0, 21)]

# Add one point in the middle of a triangle and check if the old triangle and edges are removed and new triangles are added
def test_add_single_point_to_mesh():
    dummy_konkomesh = bowyer_watson.KonkoMesh([(0, 0), (1, 0), (0, 1)])
    dummy_konkomesh.add_triangle((0, 1, 2))
    point = (0.5, 0.5)
    bowyer_watson.add_single_point_to_mesh(dummy_konkomesh, point)
    assert point in dummy_konkomesh.get_vertices()
    assert (0, 1, 3) in dummy_konkomesh.get_triangles()
    assert (1, 2, 3) in dummy_konkomesh.get_triangles()
    assert (0, 2, 3) in dummy_konkomesh.get_triangles()

# Figure out how to test the visualisation logic and automatically close the window. Mock patch and inserting plt as dependecy considered.
# Partial success, at least the window no longer opens.
@patch("src.bowyer_watson.matlib_visualiser.matlib_visualisation")
def test_main(mock_visualisation):
    bowyer_watson.main()
    mock_visualisation.assert_called_once()