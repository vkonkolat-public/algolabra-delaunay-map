import random

from src.bowyer_watson import bowyer_watson
from src.delaunay import (
    compare_triangle_sets,
    delaunay_triangulation_using_scipy_delaunay,
)

SET_RANDOM_SEED = 42
# NumPy random seed 42 first values are apparently pretty well known and often used.....
# Keep your eye out for these in "official" graphs and such, they tend to contain the random sequence

def test_compare_triangle_sets_ignores_vertex_and_list_order():
    first = [(0, 1, 2), (2, 3, 4)]
    second = [(4, 3, 2), (2, 0, 1)]

    only_in_first, only_in_second = compare_triangle_sets(first, second)

    assert only_in_first == set()
    assert only_in_second == set()


def test_compare_triangle_sets_reports_mismatches():
    first = [(0, 1, 2), (2, 3, 4)]
    second = [(0, 1, 2), (1, 3, 4)]

    only_in_first, only_in_second = compare_triangle_sets(first, second)

    assert only_in_first == {(2, 3, 4)}
    assert only_in_second == {(1, 3, 4)}


def test_bowyer_watson_matches_scipy_for_seeded_point_set():
    points = [
        (0.9888989899989898, 0.1231231231231231),
        (0.1222121212221212, 0.1919191919191919),
        (0.3434344434343434, 0.4242424242424242),
        (0.4545554545455545, 0.6969696969696969),
        (0.5666565656565565, 0.5559000555900069),
    ]

    own_triangles = bowyer_watson(points).get_triangles()
    scipy_triangles = delaunay_triangulation_using_scipy_delaunay(points)

    only_in_first, only_in_second = compare_triangle_sets(own_triangles, scipy_triangles) 
    
    assert only_in_first == set()
    assert only_in_second == set()
    

def test_integration_compare_triangle_sets_with_bowyer_watson_and_scipy():
    random_generator = random.Random(SET_RANDOM_SEED)
    points = [
        (random_generator.uniform(0, 1000), random_generator.uniform(0, 1000))
        for _ in range(500)
    ]

    mesh = bowyer_watson(points)
    other_mesh = delaunay_triangulation_using_scipy_delaunay(mesh.get_vertices())

    only_in_bowyer_watson, only_in_scipy = compare_triangle_sets(
        mesh.get_triangles(),
        other_mesh,
    )

    assert only_in_bowyer_watson == set()
    assert only_in_scipy == set()

def test_integration_compare_triangle_sets_with_bowyer_watson_and_scipy_heavy_duty_long_time():
    random_generator = random.Random(SET_RANDOM_SEED)
    points = [
        (random_generator.uniform(0, 1000), random_generator.uniform(0, 1000))
        for _ in range(1600)
    ]

    mesh = bowyer_watson(points)
    other_mesh = delaunay_triangulation_using_scipy_delaunay(mesh.get_vertices())

    only_in_bowyer_watson, only_in_scipy = compare_triangle_sets(
        mesh.get_triangles(),
        other_mesh,
    )

    assert only_in_bowyer_watson == set()
    assert only_in_scipy == set()