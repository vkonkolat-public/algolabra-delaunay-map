import triangulate
import math

# KonkoMesh turned out to be inefficient for n log n algorithm, I need to remember the basics and keep adding O(n) efficiency structures.
# Triangles indexed, easy triangle removal, what triangles are next to each other
# Probably a separate triangle class that hold references to triangles it is adjacent to
# When a triangle is removed the adjacent triangles can have their edges changed
# and neighbours updated
# Also look up Directed Acyclip Graph (running out of time here chieg)
# Remember walking strategy and Hillbert. Sorting all points before actions? How does that deal with
# inserting new points one by one

# If the inserted points are all close to each other, picking the last created triangles as starting point for the search 
# saves time

# Store the circumricle for each triangle for easy lookup
# The radius check has to be double cheked (Shewcuck)
# Triangle creation init could calculate the info and add it
# When creating multiple triangles to fill the start shape,
# how the fuck am I gonna refer to triangles that don't even exist yet?
# Hollon what if create a list of triangles that has 20 000 000 empty triangle slots and call it a day?
# Or when a triangle is deleted, I add it's index to some kind of list of free triangles to keep the index amount from bloating

# I'm not feeling too good about a head approach.



class HelMesh:
    def __init__(self):
        self.triangles = [] * 200000
        self.last_added_triangle_index = -1

class Edge:
    # These little fuckers will be half-edges in preparation for DAG and shit
    def __init__(self, vertex1: int, vertex2: int):
        self.vertex1 = vertex1
        self.vertex2 = vertex2
        self.triangles = set()  # Set of triangle indexes that share this edge

    def add_triangle(self, triangle_index: int):
        self.triangles.add(triangle_index)

    def remove_triangle(self, triangle_index: int):
        self.triangles.discard(triangle_index)

    def get_triangles(self) -> set:
        return self.triangles

class Triangle:
    def __init__(self, A, B, C):
        self.point_a = A
        self.point_b = B
        self.point_c = C
        
        self.edge_ab = Edge(self.point_a, self.point_b)
        self.edge_bc = Edge(self.point_b, self.point_c)
        self.edge_ca = Edge(self.point_c, self.point_a)

        self.circumcenter = None 
        self.radius = None
        self.calculate_circumcircle() # This bad boy sets circumcenter and radius

        self.triangle_index = None  #
        self.neighbors = set()

    def calculate_circumcircle(self):
        # Yeah, so, future me said this is going to cause floating point errors, especially when the points are in a sub-integer set or special cases
        # There is a more robust check
        # https://people.eecs.berkeley.edu/~jrs/meshpapers/robnotes.pdf
        # Kopioi tämä suoraan

        ax, ay = self.point_a
        bx, by = self.point_b
        cx, cy = self.point_c
        denominator = 2 * (
            ax * (by - cy)
            + bx * (cy - ay)
            + cx * (ay - by)
        )
        if denominator == 0:
            raise ValueError("Nogot gik fel")

        a_squared = ax**2 + ay**2
        b_squared = bx**2 + by**2
        c_squared = cx**2 + cy**2

        center_x = (
            a_squared * (by - cy)
            + b_squared * (cy - ay)
            + c_squared * (ay - by)
        ) / denominator

        center_y = (
            a_squared * (cx - bx)
            + b_squared * (ax - cx)
            + c_squared * (bx - ax)
        ) / denominator

        self.circumcenter = (center_x, center_y)
        self.radius = math.hypot(ax - center_x, ay - center_y)

    def is_point_inside_circumcircle(self, point):
        if self.circumcenter is None or self.radius is None:
            raise ValueError("Nogot gik fel: Mustikkamuffini is point insuide circumccircle fuck up")

        dx = point[0] - self.circumcenter[0]
        dy = point[1] - self.circumcenter[1]
        distance_squared = dx * dx + dy * dy
        return distance_squared < self.radius * self.radius

def points_to_hillberg():
    # Yeah the meat of this one is mapping two dimensions to one dimension. Extra step was needed to decode closeness
    # It only makes sense to use powers of two so n^8 or n^16 -1 gives about 60000 x 60000 little boxes
    pass

def main():

        my_triangle = Triangle((-1, 0), (1, 0), (0, 1))
        print()
        print("Triangle circumcenter:", my_triangle.circumcenter)
        print("Triangle radius:", my_triangle.radius)

        my_triangle = Triangle((0, 0), (1, 0), (0, 1))
        print()
        print("Triangle circumcenter:", my_triangle.circumcenter)
        print("Triangle radius:", my_triangle.radius)

        print()
        result = my_triangle.is_point_inside_circumcircle((0.2, 0.2))
        print("Is point (0.2, 0.2) inside circumcircle? (Should be true)" , result)
        print()
        result = my_triangle.is_point_inside_circumcircle((1, 1))
        print("Is point (1, 1) inside circumcircle (Should be true)?", result)
        print()
        result = my_triangle.is_point_inside_circumcircle((4, 4))
        print("Is point (4, 4) inside circumcircle (Should be false)?", result)



if __name__ == "__main__":
        main()