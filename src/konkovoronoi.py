from konkomesh import KonkoMesh
from triangulate import is_point_in_circumcircle

# Class for holding Voronoi triangulation data.abs
# Triangulaation kolmion ympärysympyrän keskipiste on Voronoi piste
# Triangulaation edgeä vastaa voronoi edge, mutta kohtisuoraan
## Ulkorajoilla edge saadaan pisteestä lähtevästä puolisuorasta joka on kohtisuoraan edgeä vastaan, parhaiten esitetty alkukoordinaattina ja normalisoituna suuntavektorina
# Jokaisen triangulaation pisteen pitää päätyä voronoi-alueen sisäpuolelle
# Jos kaksi kolmiota triangulaatiossa jakaa edgen, niiden välillä on voronoi-edge
# Ulko-kolmiot ja niiden tunnistaminen
## Half-edget olis ollut hyödyllisiä tässä
### Kolmion edget jotka EIVÄT jaa samaa edgeä minkään muun kolmion kanssa?
# Think about integrating the circumcicle center and radisu passing later

# TODO: Look if this is offered by math libraries
# Make sure it returns floats between (0,1)


    

class KonkoVoronoi:
    def __init__(self, delaunay: KonkoMesh):
        self._delaunay = delaunay
        self._d_vertices = delaunay.get_vertices()
        self._d_edges = delaunay.get_edges()
        sekf._d_triangles = delaunay.get_triangles()
        self._vertices : tuple(float, float) = []
        self._inner_edges : list[tuple(int, int)] = []
        # This gets a bit fucky, the best structure representation I can come up with at the moment is a point and a normalised direction vector as tuple.
        # [0][1] are point, [2][3] are normalisd direction vector
        self._boundary_edges: tuple(float, float, float, float) = []
        # self._areas: [] # This doesn't seem appropriate here, constructed by the visualiser


