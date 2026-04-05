"""Sketch an Amati outline according to Simone Zopf's method outlined here:
https://maestronet.com/forum/index.php?/topic/361178-interesting-system-to-draw-cremonese-violin-outlines/

I'm not hugely convinced with this method; it's clearly not usable as is.  Any bugs noticed in my interpretation of
the instructions would be welcome but I don't think what is described is what is drawn in the example sketch.
"""

import cremonasketch as cs


oncia = 18.66  # 1 oncia=18.66mm

# Start with a centreline
origin = cs.Point(0, 0, label="Origin", draw=True)
centreline = cs.VerticalLine(p=origin, draw=True)

# draw concentric circles of 1" to 9" and 5.5"
c1 = cs.Circle(label="1", centre=origin, edge=cs.Point(0, 1 * oncia), draw=True)
c2 = cs.Circle(label="2", centre=origin, edge=cs.Point(0, 2 * oncia), draw=True)
c3 = cs.Circle(label="3", centre=origin, edge=cs.Point(0, 3 * oncia), draw=True)
c4 = cs.Circle(label="4", centre=origin, edge=cs.Point(0, 4 * oncia), draw=True)
c5 = cs.Circle(label="5", centre=origin, edge=cs.Point(0, 5 * oncia), draw=True)
c55 = cs.Circle(label="5.5", centre=origin, edge=cs.Point(0, 5.5 * oncia), draw=True)
c6 = cs.Circle(label="6", centre=origin, edge=cs.Point(0, 6 * oncia), draw=True)
c7 = cs.Circle(label="7", centre=origin, edge=cs.Point(0, 7 * oncia), draw=True)
c8 = cs.Circle(label="8", centre=origin, edge=cs.Point(0, 8 * oncia), draw=True)
c9 = cs.Circle(label="9", centre=origin, edge=cs.Point(0, 9 * oncia), draw=True)

# bridge position: 1" down from centre
bridge_position = cs.HorizontalLine(
    label="Bridge position",
    p=origin.offset(delta_y=1 * oncia),
    dx=0,
    dy=0.5,
    draw=True,
)

# upper bouts: on 6", radius 3.5", centre 1" from edge.

upper_bout_centre = origin.offset(delta_y=-6 * oncia).offset(delta_x=1 * oncia)

upper_bout_circle = cs.Circle(
    label="Upper bout circle",
    centre=upper_bout_centre,
    edge=upper_bout_centre.offset(delta_x=3.5 * oncia),
    draw=True,
    style={"stroke": "red"},
)

# lower bouts:on 5.5", radius 4", 1.5" from centre

lower_bout_centre = origin.offset(delta_y=5.5 * oncia, delta_x=1.5 * oncia)
lower_bout_circle = cs.Circle(
    label="Lower bout circle",
    centre=lower_bout_centre,
    edge=lower_bout_centre.offset(delta_x=4 * oncia),
    draw=True,
    style={"stroke": "red"},
)

c_bout_centre_line = cs.HorizontalLine(
    label="C bout centre line", p=origin.offset(delta_y=-1 * oncia), draw=True
)

c_bout_centre = origin.offset(delta_y=-1 * oncia, delta_x=8 * oncia)
c_bout_circle = cs.Circle(
    label="C bout circle",
    centre=c_bout_centre,
    edge=c_bout_centre.offset(delta_x=5 * oncia),
    draw=True,
    style={"stroke": "red"},
)


# The lower corner circles are located with three 6.5" radius circles centred
# on -4, -0.5, 5.5


# start by creating a circle factory:
def centre_locating_circle(offset, radius):
    return cs.Circle(
        centre=origin.offset(delta_y=offset),
        edge=origin.offset(delta_y=offset, delta_x=radius),
        draw=True,
        style={"stroke": "blue"},
    )


circle_4 = centre_locating_circle(-4 * oncia, 6.5 * oncia)
circle_05 = centre_locating_circle(-0.5 * oncia, 6.5 * oncia)
circle_55 = centre_locating_circle(5.5 * oncia, 6.5 * oncia)

top_lower_corner_centre = circle_4.intersect_circle(
    other=circle_55, how="right", draw=True
)
bottom_lower_corner_centre = circle_05.intersect_circle(
    other=circle_55, how="right", draw=True
)

top_lower_corner_circle = cs.Circle(
    centre=top_lower_corner_centre,
    edge=top_lower_corner_centre.offset(delta_x=1 * oncia),
    draw=True,
    style={"stroke": "red"},
)
bottom_lower_corner_circle = cs.Circle(
    centre=bottom_lower_corner_centre,
    edge=bottom_lower_corner_centre.offset(delta_x=1 * oncia),
    draw=True,
    style={"stroke": "red"},
)

# The upper corner locating circles are located with three circles of
# 5.5" radius centred at -6,-1.5, 2"

circle_2 = centre_locating_circle(2 * oncia, radius=5.5 * oncia)
circle_15 = centre_locating_circle(-1.5 * oncia, radius=5.5 * oncia)
circle_6 = centre_locating_circle(-6 * oncia, radius=5.5 * oncia)

top_upper_corner_centre = circle_6.intersect_circle(
    other=circle_15, draw=True, how="right"
)
bottom_upper_corner_centre = circle_6.intersect_circle(
    other=circle_2, draw=True, how="right"
)

top_upper_corner_circle = cs.Circle(
    centre=top_upper_corner_centre,
    edge=top_upper_corner_centre.offset(delta_x=1 * oncia),
    draw=True,
    style={"stroke": "red"},
)

lower_upper_corner_circle = cs.Circle(
    centre=bottom_upper_corner_centre,
    edge=bottom_upper_corner_centre.offset(delta_x=1 * oncia),
    draw=True,
    style={"stroke": "red"},
)

cs.render("out.svg")
