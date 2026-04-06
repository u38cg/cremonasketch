"""CremonaSketch: an impure straightedge and compass drawing tool, rendering to SVG.

Configuration variables (default):
units (mm): any unit that an SVG can interpret.  All numbers are in this unit.
*_style:    default styles for element drawing.  Individual fields can be added or over-ridden by passing a dictionary
            when instantiating an element.  Fields are as per the svg.py module.
css_style:  CSS styles made available to the generated SVG.  Note inline style can be fed to individual elements as well.
margin:     margin to add around the edge of the finished SVG.

Classes
=======

Canvas_:        This class is not intended to be used by the user.  A canvas object is instantiated by the module and written
                to by other classes as required.  The user calls render() to render the finished SVG
Point:          A point and optional label in the x-y plane.  Note we use the computer graphics y-axis, where
                y increases going down the page or screen.
Circle:         A circle and optional label.
CircleArc       An arc of a circle, given a circle and two points defining the start and end of the arc. Since this is usually
                a finished outline, the default style is bolder in width.
InfiniteLine    A construction line through two points which extends across the whole image
                Since SVG has no concept of a truly infinite line (who does?), the endpoints are placed off the visible
                image.  This requires some guesswork.  If the guess is too small, you may need to increase the mult parameter,
                usually by a factor of ten.
HorizontalLine  A horizontal InfiniteLine through a Point.
VerticalLine    A vertical InfiniteLine through a Point.
Line            A line between two Points. Since this is usually a finished outline, the default style is bolder in width.

"""

from math import pi, sin, cos, atan2
import os
import sys
import subprocess

from typing import Union

import svg


# Utility to open file on render, cross-platform:


def open_file(filename):
    if sys.platform == "win32":
        os.startfile(filename)
    else:
        opener = "open" if sys.platform == "darwin" else "xdg-open"
        subprocess.call([opener, filename])


# drawing units:    must be a unit recognised by SVG.
#                   it is recommended to stick to mm
#                   and use one of the supplied multipliers
#                   below for other unit systems. Note the
#                   multipliers are only valid for mm!
#
#                   Valid SVG units are mm, cm, in, px, pt, pc
units = "mm"

ONCIA = 18.66  # 1 [Cremonese] oncia = 18.66mm
INCH = 25.4  # 1 inch = 25.4mm

# default element styles
# You can edit these in your script to change the default for your drawing, or you can pass
# in specific over-rides for any one-off changes.
point_style = {"r": "0.5", "stroke": "red", "fill": "red", "stroke_width": "0.1"}
circle_style = {"stroke": "green", "fill": "none", "stroke_width": "0.1"}
infinite_line_style = {"stroke": "blue", "stroke_width": "0.1"}
line_style = {"stroke": "blue", "stroke_width": "0.5"}
arc_style = {"stroke": "blue", "fill": "none", "stroke_width": "0.5"}

# CSS style fed to SVG.  The text-anchor/dominant-baseline fields say that text labels
# should be at the top right corner.  You could also change the font characteristics.
css_style = """
.label-text {
    font-size:1mm;
    font-family: Arial, sans-serif;
    text-anchor: end;
    dominant-baseline: hanging;
    }"""

# default margin for finished SVG
margin = 10


class Canvas_:
    """This class is not intended to be directly accessed by the user.  It maintains a list of SVG elements as the figure
    is built up then renders them.  It also keeps track of the size of the image and increases it as needed."""

    def __init__(self):
        """Initialise the Canvas_ object with a list of elements and the current bounding box."""
        self.elements = [svg.Style(text=css_style)]
        self.min_x = 0
        self.min_y = 0
        self.max_x = 0
        self.max_y = 0

    def add_elements(self, elements, bounds):
        """Add a list of elements to self.elements.  The caller is responsible for correctly supplying the bounding box; this
        is because the elements are pre-built before being sent here."""
        self.min_x = min(self.min_x, bounds[0])
        self.min_y = min(self.min_y, bounds[1])
        self.max_x = max(self.max_x, bounds[2])
        self.max_y = max(self.max_y, bounds[3])
        for element in elements:
            self.elements.append(element)

    def render(
        self, filename, start=False, min_x=None, min_y=None, width=None, height=None
    ):
        """calculate the lower left corner and add on allowance for margins, then build SVG object and render it to filename.
        Alternatively the caller can specify their own viewbox"""
        width = width if width is not None else self.max_x - self.min_x + 2 * margin
        height = height if height is not None else self.max_y - self.min_y + 2 * margin
        min_x = min_x if min_x is not None else self.min_x - margin
        min_y = min_y if min_y is not None else self.min_y - margin
        self.svg = svg.SVG(
            width=str(width) + units,
            height=str(height) + units,
            viewBox=svg.ViewBoxSpec(min_x, min_y, width, height),
            elements=self.elements,
        )
        with open(filename, "w") as f:
            f.write(self.svg.as_str())
        if start:
            open_file(filename)
        print(f"Viewbox ({min_x=}, {min_y=}, {width=}, {height=})")


canvas_ = Canvas_()


def render(filename, start=False, min_x=None, min_y=None, width=None, height=None):
    """Called by the user to render the SVG and write to a file.  The start parameter if True asks the operating system to
    attempt to open the SVG using the default program."""
    canvas_.render(filename, start, min_x, min_y, width, height)


class Point:
    """Point object at (x, y).  Available methods: distance (from another point), midpoint (between two points), offset (new
    point at offset), choose (select between two points by position), elements (get a list of SVG elements to draw the Point),
    paint (draw the object)."""

    def __init__(
        self, x=0.0, y=0.0, label="", dx=-0.2, dy=0.2, draw=False, style=point_style
    ):
        """Create a Point object at (x, y) with optional label and style.  The label position can be adjusted with dx, dy.  The
        draw parameter must be set True to be visible"""
        self.label = label
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.draw = draw
        self.style = dict(point_style)  # don't mutate point_style
        self.style.update(style)
        if self.draw:
            self.paint()

    def __repr__(self):
        """A string representation returning type, label, and position."""
        return f"{'Point' if self.label == '' else 'Point ' + self.label} ({self.x}, {self.y})"

    def distance(self, other):
        """The distance from Point self to Point other"""
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5

    def midpoint(self, other):
        """The midpoint of Point self and Point other"""
        return Point(
            x=(self.x + other.x) / 2,
            y=(self.y + other.y) / 2,
            label=f"midpoint of {self.label}, {other.label}",
            draw=False,
        )

    def offset(
        self,
        delta_x=0.0,
        delta_y=0.0,
        label="",
        dx=-0.2,
        dy=0.2,
        draw=False,
        style=point_style,
    ):
        """Return a new Point with given offset.  Note: delta_x,y are *point* offsets;
        dx,dy are offsets for the *label*"""
        return Point(
            x=self.x + delta_x,
            y=self.y + delta_y,
            label=label,
            dx=dx,
            dy=dy,
            draw=draw,
            style=style,
        )

    def choose(self, other: "Point", how="top", label="", dx=0, dy=0, draw=False):
        """Select between two Points according to which is top, left, right, or bottom-most"""
        if how == "top" and self.y != other.y:
            intersect = (
                self if self.y < other.y else other
            )  # < because y increases downwards so less than means it is above
        elif how == "top" and self.y == other.y:
            raise ValueError(
                f"Choosing intersect by {how} but points have equal y position."
            )
        if how == "bottom" and self.y != other.y:
            intersect = self if self.y > other.y else other
        elif how == "bottom" and self.y == other.y:
            raise ValueError(
                f"Choosing intersect by {how} but points have equal y position."
            )
        if how == "left" and self.x != other.x:
            intersect = self if self.x < other.x else other
        elif how == "left" and self.x == other.x:
            raise ValueError(
                f"Choosing intersect by {how} but points have equal x position."
            )
        if how == "right" and self.x != other.x:
            intersect = self if self.x > other.x else other
        elif how == "right" and self.x == other.x:
            raise ValueError(
                f"Choosing intersect by {how} but points have equal x position."
            )
        intersect.label = label
        intersect.dx = dx
        intersect.dy = dy
        if draw:
            intersect.draw = True
            intersect.paint()
        return intersect

    def elements(self):
        """Return the SVG elements to draw the Point"""
        return [
            svg.Text(
                class_="label-text",
                x=self.x,
                y=self.y,
                dx=self.dx,
                dy=self.dy,
                text=self.label,
            ),
            svg.Circle(cx=self.x, cy=self.y, **self.style),
        ]

    def paint(self):
        """Draw the point"""
        bounds = [self.x, self.y, self.x, self.y]
        canvas_.add_elements(self.elements(), bounds)


class Circle:
    def __init__(
        self,
        label="",
        centre=Point(draw=False),
        edge=Point(draw=False),
        dx=0,
        dy=0,
        draw=False,
        style=circle_style,
    ):
        """Circle object centred on Point centre, passing through Point edge.  Available methods: intersect_circle
        (find intersections of two circles), elements, paint."""
        self.label = label
        self.centre = centre
        self.edge = edge
        self.radius = centre.distance(edge)
        self.draw = draw
        self.dx = -self.radius * 0.707 - dx  # cos(45)==0.707
        self.dy = self.radius * 0.707 + dy
        self.style = dict(circle_style)
        self.style.update(style)
        if self.draw:
            self.paint()

    def __repr__(self):
        return f"Circle {self.label} on {self.centre} passing through {self.edge}"

    def intersect_circle(self, other, how, label="", dx=0, dy=0, draw=False):
        """Take two circles and return their intersection as a Point(). Use the how= parameter to
        select which one of two intersections is returned.
        how= must be one of 'top', 'bottom', 'left', or 'right'.
        """
        if how not in ["top", "bottom", "left", "right"]:
            raise ValueError(
                f"how={how} not one of 'top', 'bottom', 'left', or 'right'."
            )

        d = self.centre.distance(other.centre)

        # Check solution existence
        if (
            d > self.radius + other.radius
            or d < abs(self.radius - other.radius)
            or d == 0
        ):
            raise ValueError(
                "The circles do not intersect, or are contained or coincident"
            )

        a = (self.radius**2 - other.radius**2 + d**2) / (
            2 * d
        )  # distance from c1.centre to midpoint of intersections
        h = (
            self.radius**2 - a**2
        ) ** 0.5  # distance from intersection to midpoint of intersections

        x = self.centre.x + a * (other.centre.x - self.centre.x) / d
        y = self.centre.y + a * (other.centre.y - self.centre.y) / d

        rx = -(self.centre.y - other.centre.y) * (h / d)
        ry = (self.centre.x - other.centre.x) * (h / d)

        p1 = Point(x=x + rx, y=y + ry, draw=False)
        p2 = Point(x=x - rx, y=y - ry, draw=False)

        return p1.choose(p2, how=how, label=label, dx=dx, dy=dy, draw=draw)

    def elements(self):
        """Return the SVG elements to draw the Circle"""
        return [
            svg.Text(
                class_="label-text",
                x=self.centre.x,
                y=self.centre.y,
                dx=self.dx,
                dy=self.dy,
                text=self.label,
            ),
            svg.Circle(cx=self.centre.x, cy=self.centre.y, r=self.radius, **self.style),
        ]

    def paint(self):
        bounds = [
            self.centre.x - self.radius,
            self.centre.y - self.radius,
            self.centre.x + self.radius,
            self.centre.y + self.radius,
        ]
        canvas_.add_elements(self.elements(), bounds)


class CircleArc:
    def __init__(
        self,
        label="",
        centre=Point(draw=False),
        edge=Point(draw=False),
        p1=Point(draw=False),
        p2=Point(draw=False),
        dx=0,
        dy=0,
        draw=False,
        style=arc_style,
    ):
        """Draw an arc clockwise with centre, edge points from the
        direction defined by point p1 to the direction defined by p2"""
        self.label = label
        self.centre = centre
        self.edge = edge
        self.p1 = p1
        self.p2 = p2
        self.radius = centre.distance(edge)
        self.draw = draw
        self.dx = dx
        self.dy = dy
        self.style = dict(circle_style)
        self.style.update(style)
        if self.draw:
            self.paint()

    def __repr__(self):
        return f"Circle arc {self.label} on {self.centre} passing through {self.edge} between {self.p1, self.p2}"

    def intersect_circle(self, other, how, label="", dx=0, dy=0, draw=False):
        """Take two circles and return their intersection as a Point(). Use the how= parameter to
        select which one of two intersections is returned.
        how= must be one of 'top', 'bottom', 'left', or 'right'.
        """
        if how not in ["top", "bottom", "left", "right"]:
            raise ValueError(
                f"how={how} not one of 'top', 'bottom', 'left', or 'right'."
            )

        d = self.centre.distance(other.centre)

        # Check solution existence
        if (
            d > self.radius + other.radius
            or d < abs(self.radius - other.radius)
            or d == 0
        ):
            raise ValueError(
                "The circles do not intersect, or are contained or coincident"
            )

        a = (self.radius**2 - other.radius**2 + d**2) / (
            2 * d
        )  # distance from c1.centre to midpoint of intersections
        h = (
            self.radius**2 - a**2
        ) ** 0.5  # distance from intersection to midpoint of intersections

        x = self.centre.x + a * (other.centre.x - self.centre.x) / d
        y = self.centre.y + a * (other.centre.y - self.centre.y) / d

        rx = -(self.centre.y - other.centre.y) * (h / d)
        ry = (self.centre.x - other.centre.x) * (h / d)

        p1 = Point(x=x + rx, y=y + ry, draw=False)
        p2 = Point(x=x - rx, y=y - ry, draw=False)

        return p1.choose(p2, how=how, label=label, dx=dx, dy=dy, draw=draw)

    def arc_path(self):
        """
        Internal method: manufacture and return SVG path string for self
        """

        # radius
        r = self.centre.distance(self.edge)

        # angles from center
        theta1 = atan2(self.p1.y - self.centre.y, self.p1.x - self.centre.x)
        theta2 = atan2(self.p2.y - self.centre.y, self.p2.x - self.centre.x)

        # points on circle
        x1 = self.centre.x + r * cos(theta1)
        y1 = self.centre.y + r * sin(theta1)

        x2 = self.centre.x + r * cos(theta2)
        y2 = self.centre.y + r * sin(theta2)

        # angle difference (normalize to 0..2π)
        dtheta = (theta2 - theta1) % (2 * pi)

        # flags
        large_arc = 1 if dtheta > pi else 0
        sweep = 1  # counterclockwise

        # now we know the starting point, set dx and dy so the label goes in a sensible place
        self.dx += x1
        self.dy += y1

        return f"M {x1} {y1} A {r} {r} 0 {large_arc} {sweep} {x2} {y2}"

    def elements(self):
        """Return the SVG elements to draw the CircleArc"""
        return [
            svg.Path(d=self.arc_path(), **self.style),
            svg.Text(
                class_="label-text",
                x=self.centre.x,
                y=self.centre.y,
                dx=self.dx,
                dy=self.dy,
                text=self.label,
            ),
        ]

    def paint(self):
        # this is a bit simple and could be improved to take account of where the arc is actually painted
        bounds = [
            self.centre.x - self.radius,
            self.centre.y - self.radius,
            self.centre.x + self.radius,
            self.centre.y + self.radius,
        ]
        canvas_.add_elements(self.elements(), bounds)


class InfiniteLine:
    def __init__(
        self,
        label="",
        p1=Point(draw=False),
        p2=Point(draw=False),
        dx=0,
        dy=0,
        mult=10000,
        draw=False,
        style=infinite_line_style,
    ):
        """A nominally infinite line through Points p1, p2"""
        self.label = label
        self.p1 = p1
        self.p2 = p2
        self.midpoint = p1.midpoint(p2)
        self.dx = dx
        self.dy = dy
        self.mult = mult
        self.draw = draw
        self.style = dict(infinite_line_style)
        self.style.update(style)
        if self.draw:
            self.paint()

    def __repr__(self):
        return f"Line {self.label} through {self.p1.label} and {self.p2.label}"

    def intersect_circle(
        self, circle: "Circle", how="top", label="", dx=0, dy=0, draw=False
    ):
        x_d = self.p2.x - self.p1.x
        y_d = self.p2.y - self.p1.y

        A = x_d**2 + y_d**2
        B = 2 * (
            x_d * (self.p1.x - circle.centre.x) + y_d * (self.p1.y - circle.centre.y)
        )
        C = (
            (self.p1.x - circle.centre.x) ** 2
            + (self.p1.y - circle.centre.y) ** 2
            - circle.radius**2
        )

        disc = B * B - 4 * A * C

        if disc < 0:
            raise ValueError(f"Point {self} and circle {circle} do not intersect")

        sqrt_disc = disc**0.5
        t1 = (-B + sqrt_disc) / (2 * A)
        t2 = (-B - sqrt_disc) / (2 * A)

        p1 = Point(x=self.p1.x + t1 * x_d, y=self.p1.y + t1 * y_d, draw=False)
        p2 = Point(x=self.p1.x + t2 * x_d, y=self.p1.y + t2 * y_d, draw=False)

        if disc == 0:  # tangent
            return p1

        return p1.choose(other=p2, how=how, label=label, dx=dx, dy=dy, draw=draw)

    def elements(self):
        """Return the SVG elements to draw the InfiniteLine"""
        # We don't at this time know the viewBox, so we just take the two points, locate them on the current bounds
        # and multiply them by 100 and hope that's enough. If not, the user can increase mult.

        delta_x = self.p1.x - self.p2.x
        delta_y = self.p1.y - self.p2.y

        try:
            slope = delta_y / delta_x
        except ZeroDivisionError:
            slope = 1e99
        x1 = self.p1.x - self.mult
        y1 = self.p1.y - self.mult * slope
        x2 = self.p2.x + self.mult
        y2 = self.p2.y + self.mult * slope

        return [
            svg.Text(
                class_="label-text",
                x=self.midpoint.x,
                y=self.midpoint.y,
                dx=self.dx,
                dy=self.dy,
                text=self.label,
            ),
            svg.Line(x1=x1, y1=y1, x2=x2, y2=y2, **self.style),
        ]

    def paint(self):
        bounds = [
            min(self.p1.x, self.p2.x),
            min(self.p1.y, self.p2.y),
            max(self.p1.x, self.p2.x),
            max(self.p1.y, self.p2.y),
        ]
        canvas_.add_elements(self.elements(), bounds)


def HorizontalLine(
    label="",
    p=Point(draw=False),
    dx=0,
    dy=0,
    mult=10000,
    draw=False,
    style=infinite_line_style,
):
    p2 = Point(x=p.x + 1, y=p.y, draw=False)
    return InfiniteLine(
        label=label, p1=p, p2=p2, dx=dx, dy=dy, mult=mult, draw=draw, style=style
    )


def VerticalLine(
    label="",
    p=Point(draw=False),
    dx=0,
    dy=0,
    mult=10000,
    draw=False,
    style=infinite_line_style,
):
    p2 = Point(x=p.x, y=p.y + 1, draw=False)
    return InfiniteLine(
        label=label, p1=p, p2=p2, dx=dx, dy=dy, mult=mult, draw=draw, style=style
    )


class Line:
    def __init__(
        self,
        label="",
        p1=Point(draw=False),
        p2=Point(draw=False),
        dx=0,
        dy=0,
        draw=False,
        style=line_style,
    ):
        self.label = label
        self.p1 = p1
        self.p2 = p2
        self.midpoint = p1.midpoint(p2)
        self.dx = dx
        self.dy = dy
        self.draw = draw
        self.style = dict(line_style)
        self.style.update(style)
        if self.draw:
            self.paint()

    def __repr__(self):
        return f"Line {self.label} between {self.p1.label} and {self.p2.label}"

    def intersect_circle(
        self, circle: "Circle", how="top", label="", dx=0, dy=0, draw=False
    ):
        x_d = self.p2.x - self.p1.x
        y_d = self.p2.y - self.p1.y

        A = x_d**2 + y_d**2
        B = 2 * (
            x_d * (self.p1.x - circle.centre.x) + dy * (self.p1.y - circle.centre.y)
        )
        C = (
            (self.p1.x - circle.centre.x) ** 2
            + (self.p1.y - circle.centre.y) ** 2
            - circle.radius**2
        )

        disc = B * B - 4 * A * C

        if disc < 0:
            raise ValueError(f"Point {self} and circle {circle} do not intersect")

        sqrt_disc = disc**0.5
        t1 = (-B + sqrt_disc) / (2 * A)
        t2 = (-B - sqrt_disc) / (2 * A)

        p1 = Point(x=self.p1.x + t1 * x_d, y=self.p1.y + t1 * y_d, draw=False)
        p2 = Point(x=self.p1.x + t2 * x_d, y=self.p1.y + t2 * y_d, draw=False)

        if disc == 0:  # tangent
            return p1

        return p1.choose(other=p2, how=how, label=label, dx=dx, dy=dy, draw=draw)

    def intersect_line(
        self, other: Union["Line", "InfiniteLine"], label="", dx=0, dy=0, draw=False
    ):
        # x1, y1 = p1 self.p1
        # x2, y2 = p2 self.p2
        # x3, y3 = p3 other.p1
        # x4, y4 = p4 other.p2
        D = (self.p1.x - self.p2.x) * (other.p1.y - other.p2.y) - (
            self.p1.y - self.p2.y
        ) * (other.p1.x - other.p2.x)
        if D == 0:
            raise ValueError(f"Lines {self}, {other} are parallel or coincident")
        d1 = self.p1.x * self.p2.y - self.p1.y * self.p2.x
        d2 = other.p1.x * other.p2.y - other.p1.y * other.p2.x
        x = (d1 * (other.p1.x - other.p2.x) - (self.p1.x - self.p2.x) * d2) / D
        y = (d1 * (other.p1.y - other.p2.y) - (self.p1.y - self.p2.y) * d2) / D
        return Point(x=x, y=y, label=label, dx=dx, dy=dy, draw=draw)

    def elements(self):
        """Return the SVG elements to draw the Line"""
        return [
            svg.Text(
                class_="label-text",
                x=self.midpoint.x,
                y=self.midpoint.y,
                dx=self.dx,
                dy=self.dy,
                text=self.label,
            ),
            svg.Line(
                x1=self.p1.x, y1=self.p1.y, x2=self.p2.x, y2=self.p2.y, **self.style
            ),
        ]

    def paint(self):
        bounds = [
            0,
            0,
            0,
            0,
        ]  # since p1, p2 have already been created, this Line cannot increase the size of the canvas.
        canvas_.add_elements(self.elements(), bounds)


ORIGIN = Point(x=0, y=0)
XAXIS = HorizontalLine(p=ORIGIN)
YAXIS = VerticalLine(p=ORIGIN)
