## General structure
The project is a series of python modules that gradually refine an initial input of points to a 80x25 resolution map of characters, colloquically known as a "roguelike map"

- *matlib_visualiser* acts as the primary visual test and practical functionality checker

- *triangulate.py* is contains math-based support functionality
- *konkomesh.py* contains the baseline, allegedly completely trash, self made data structure carrying the whole project
- *bowyer_watson.py* takes a list of tuples (x,y) and produces a KonkoMesh containing the triangulation
- *mst_prim.py* provides Minimum Spanning Tree generation service

- *delaunay.py* handles comparison with the self-produced algorithm and established, outside provided SciPy algorithm for testing and stability purposes
- *main.py* is the entry point and handles all dungeon generating logic as well as calls the other modules for the primary functionality

### Of dubious practical use
- *konkorovonoi.py* contains the data structure for the voronoi diagram
- *matlib_voronoi_visualiser.py* visualises the generated graph

## Usage of Large Language Models
- Used to create documentation, particularly early documentation and the parts involving time complexity
- Planning and search for info sources
- Bug hunting and problem solving
- - One particularly troublesome yet grating case was finding out that "function doesn't return anything when expected to do so"

## Time and memory complexity
Despite best efforts, most of the algorithms remain at O=(n^2)
Memory complexity is considered either trivial in size or at worst n log n.

### Bowyer-Watson
According to perfomance tracking in bowyer-watson.py:
-    100: Triangulation took 0.0200~ s
-    200: Triangulation took 0.0777~ s
-    400: Triangulation took 0.3202~ s
-    800: Triangulation took 1.2311~ s
-    1600: Triangulation took 5.1191~ s
-    3200: Triangulation took: 19.2436~ s
Which adjust clearly to quadrupling the taken time to double input

### Prim MST algorithm
Follows similar n^2 efficiency.

## Avenues of improvement
To begin with the whole project was very amateurish, something you could expect of a candidate level student (nudge nudge). As seen from the *ianthehendry.com* source the whole project can and could be more or less copypasted with extremely efficient data structures. Speaking frankly, the greatest eye-opener of this project was how incredibly important right kind of data structures are for efficient data-structures. Furthermore the restriction of not being allowed to use any not self-made code made using pre-existing data structure solutions almost impossible. 

## Lähteet
- Wikipedia delaunay, watson etc.
- https://ianthehenry.com/posts/delaunay/
- https://people.csail.mit.edu/indyk/6.838-old/handouts/lec9.pdf
- Circumcenter: https://ics.uci.edu/~eppstein/junkyard/circumcenter.html
- Guibas & Stolfi https://dl.acm.org/doi/epdf/10.1145/282918.282923
- Shewcuck's error bound check https://people.eecs.berkeley.edu/~jrs/meshpapers/robnotes.pdf
- Algorithms and Networking for Cumputer Games, Jouni Smed, Harri Hakonen, ISBN.10: 0-470-01812-7