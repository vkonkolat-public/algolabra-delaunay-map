def get_determinant_for_three(a,b,c):
    ax, ay = a
    bx, by = b
    cx, cy = c

    return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)


# Returns 1 if counterclockwise, -1 if clockwise, and 0 if collinear
def get_orientation(a:tuple[float, float], b:tuple[float, float], c:tuple[float, float]) -> int:
    det = get_determinant_for_three(a, b, c)

    if det > 0:
        return 1
    elif det < 0:
        return -1
    else:
        return 0

def is_counterclockwise(a:tuple[float, float], b:tuple[float, float], c:tuple[float, float]) -> bool:
    return get_orientation(a, b, c) == 1

def check_degeneracy(a:tuple[float, float], b:tuple[float, float], c:tuple[float, float]):
    orientation = get_orientation(a, b, c)
    if orientation == 0:
        raise ValueError("A degenerate triangle has no circumcircle")

# Calculate whether point D is inside the circumcircle of triangle ABC
# If the determinant is positive, it's inside, negative outside, zero it lies on the circumcircle
# In use the three first points should remain the same while the fourth one is the point tested
# TODO: Optimise this part. Store the center and radius of the circumcircle somewhere and test the distance to check inside outside in large sets
def is_point_in_circumcircle(a:tuple[float, float], b:tuple[float, float], c:tuple[float, float], d:tuple[float, float]) -> bool:
    ax, ay = a
    bx, by = b
    cx, cy = c
    dx, dy = d

    # Check for degenerate triangle
    try:
        check_degeneracy(a, b, c)
    except ValueError as e:
        raise ValueError("Degenerate triangle: " + str(e))

    # https://ianthehenry.com/posts/delaunay/    
    # Calculate the coordinate differences between the points

    adx = ax - dx
    ady = ay - dy

    bdx = bx - dx
    bdy = by - dy

    cdx = cx - dx
    cdy = cy - dy

    # By by using the squared distances the algorithm avoids costly square root calculations (I am told)
    # and also avoids floating point inaccuracies
    # Full disclosure: math is lifted from : https://en.wikipedia.org/wiki/Delaunay_triangulation#algorithms

    ads = adx**2 + ady**2
    bds = bdx**2 + bdy**2
    cds = cdx**2 + cdy**2

    det = (
        adx * (bdy * cds - bds * cdy)
        - ady * (bdx * cds - bds * cdx)
        + ads * (bdx * cdy - bdy * cdx)
    )

    return det > 0