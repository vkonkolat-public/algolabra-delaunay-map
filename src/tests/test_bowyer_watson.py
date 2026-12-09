from src import bowyer_watson
from matplotlib import pyplot as plt
from unittest.mock import patch
from src.konkomesh import KonkoMesh
import pytest
st = bowyer_watson.set_up_super_triangle_mesh

# delta_max should be 2 here
def test_super_triangle_set_up():
    points = [(-1, 0), (1, 0), (0, 1)]
    super_triangle = st(points)
    assert isinstance(super_triangle, KonkoMesh)  
    assert super_triangle.get_vertices() == [(-20001, -20000), (20001, -20000), (0.0, 20001)]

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
def test_main_visualisation(mock_visualisation):
    bowyer_watson.main()
    mock_visualisation.assert_called_once()

def test_bowyer_watson_algorithm():
    points = [(0, 0), (1, 0), (0, 1), (0.5, 0.5), (0.25, 0.75), (0.75, 0.25)]
    mesh = bowyer_watson.bowyer_watson(points)
    assert isinstance(mesh, KonkoMesh)
    assert len(mesh.get_vertices()) == len(points)
    assert len(mesh.get_triangles()) > 0
    for triangle in mesh.get_triangles():
        for vertex_index in triangle:
            assert vertex_index < len(mesh.get_vertices())

def test_bowyer_watson_with_insufficient_points():
    points = [(0, 0), (1, 0)]  # Only two points
    try:
        bowyer_watson.bowyer_watson(points)
    except ValueError as e:
        assert str(e) == "At least three points are required for triangulation."

def test_bowyer_watson_with_degenerate_triangle():
    points = [(0, 0), (1, 0), (2, 0)]  # Collinear points
    try:
        bowyer_watson.bowyer_watson(points)
    except ValueError as e:
        assert str(e) == "Degenerate triangle: A degenerate triangle has no circumcircle"

def test_bowyer_watson_with_empty_points_input():
    points = None
    try:
        bowyer_watson.bowyer_watson(points)
    except ValueError as e:
        assert str(e) == "At least three points are required for triangulation."

def test_bowyer_watson_with_duplicate_points():
    points = [(0, 0), (1, 0), (0, 1), (0, 0), (0, 0), (2, 2), (2, 2), (2, 2)] 
    mesh = bowyer_watson.bowyer_watson(points)
    assert isinstance(mesh, KonkoMesh)
    assert len(mesh.get_vertices()) == len(set(points))  # Ensure duplicates are handled
    assert mesh.get_vertices() == [(0, 0), (1, 0), (0, 1), (2, 2)]