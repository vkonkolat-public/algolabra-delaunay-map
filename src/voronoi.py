if __package__:
    from .konkovoronoi import KonkoVoronoi
    from . import bowyer_watson
else:
    from konkovoronoi import KonkoVoronoi
    import bowyer_watson