#imports

def main() -> None:
    # Generate the dungeon map based on the triangulation, MST, and voronoi diagram
    # #  Adom style 80 x 25 map 
    # Cut the are to rooms with scaling, check point density, use MST to connect rooms. Remember the room notes from
    # the useful link in the sources, simple algorithm that prefers rooms to connecting with other corridors is a 
    # BORING algorithm and leads to problems down the line
    # Give areas some spice depending on voronoi cells. Hells, actually get the voronoi cell math propped up in hindsight (fuck)
    # Yes I can say fuck in my notes even if it is a public repo, particularly a temporary note
    pass

if __name__ == "__main__": # pragma: no cover
    main()