"""
coordgeo — A Python library for Coordinate Geometry (OOP style).

Public API Exports:
- Point, Line, Circle
- Conic sections: Parabola, Ellipse, Hyperbola
- Section formula & geometric projections
"""

__title__ = "coordgeo"
__version__ = "1.0.0"
__author__ = "Kareem Khan"

# Core geometry objects
from .point import Point
from .line import Line
from .circle import Circle

# Section & projections
from .section import section_point
from .projection import foot_of_perpendicular, perpendicular_distance, reflect_point

# Conics
from .parabola import Parabola
from .ellipse import Ellipse
from .hyperbola import Hyperbola
from .triangle import Triangle

# Public exports
__all__ = [
    "Point",
    "Line",
    "Circle",
    "section_point",
    "foot_of_perpendicular",
    "perpendicular_distance",
    "reflect_point",
    "Parabola",
    "Ellipse",
    "Hyperbola",
    "Triangle",
]
