The project is tested with automated pytest tests, branch coverage, manual visual checks and manual runtime/mesh checks performed through `__main__` entry points. SciPy is used as an independent comparison for the Bowyer-Watson triangulation.

# Automated testing

Run the test suite from the repository root with the project's uv environment:

```console
uv run pytest src
```

# Coverage

Run branch coverage from the repository root:

```console
uv run coverage run --branch -m pytest src
uv run coverage report -m
```


# Visual testing

Visual testing is manual and uses matplotlib. Close the displayed window to end a run.

- Run `uv run python src/matlib_visualiser.py` to display a small mesh containing six test points and four test triangles.
- Run `uv run python src/bowyer_watson.py` to generate a random set of 400 points, triangulate it with Bowyer-Watson, print the elapsed triangulation time, and display the resulting mesh.


For a visual run, check that the triangles cover the point set, that no obvious gaps or overlapping triangles appear, and that the display closes normally. Bowyer-Watson main runs print timing only and do not contain assertions, so these checks are diagnostic rather than automated tests.

# Testing still needed

- empty and singleton inputs;
- counterclockwise output triangles;
- absence of duplicate triangles;
- no input point inside each output circumcircle;
- edge sharing and triangle connectivity;
- robust behavior on extremely thin or near degenerate point sets;
- Voronoi and MST checking