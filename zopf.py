"""Sketch an Amati outline according to Simone Zopf's method outlined here:
https://maestronet.com/forum/index.php?/topic/361178-interesting-system-to-draw-cremonese-violin-outlines/

This drawing is presently unfinished and requires some revision.
"""

import cremonasketch as cs


oncia = 18.66  # 1 oncia=18.66mm

# Start with a centreline
origin = cs.Point(0, 0, label="O", draw=True)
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

# upper bouts: on 6", radius 3.5", centre 1" from edge.
upper_bout_midpoint = centreline.intersect_circle(
    c6, how="top", label="Upper bout midpoint", dx=-1, dy=1, draw=True
)
upper_bout_line = cs.HorizontalLine(p=upper_bout_midpoint, mult=1000, draw=True)
upper_bout_centre_locating_circle = cs.Circle(
    centre=upper_bout_midpoint,
    edge=centreline.intersect_circle(circle=c7, how="top"),
    draw=True,
)
left_upper_bout_circle_centre = upper_bout_line.intersect_circle(
    circle=upper_bout_centre_locating_circle, how="left", draw=True
)
right_upper_bout_circle_centre = upper_bout_line.intersect_circle(
    circle=upper_bout_centre_locating_circle, how="right", draw=True
)
left_upper_bout_circle_edge = cs.Point(
    x=left_upper_bout_circle_centre.x - 3.5 * oncia,
    y=left_upper_bout_circle_centre.y,
    draw=False,
)
right_upper_bout_circle_edge = cs.Point(
    x=right_upper_bout_circle_centre.x - 3.5 * oncia,
    y=right_upper_bout_circle_centre.y,
    draw=False,
)
left_upper_bout_circle = cs.Circle(
    centre=left_upper_bout_circle_centre, edge=left_upper_bout_circle_edge, draw=True
)
right_upper_bout_circle = cs.Circle(
    centre=right_upper_bout_circle_centre, edge=right_upper_bout_circle_edge, draw=True
)

lower_bout_midpoint = centreline.intersect_circle(
    c55, how="bottom", label="Lower bout midpoint", dx=1 * oncia, dy=1, draw=True
)
lower_bout_line = cs.HorizontalLine(p=lower_bout_midpoint, mult=1000, draw=True)
lower_bout_centre_locating_circle_edge = cs.Point(
    x=lower_bout_midpoint.x + 1.5 * oncia, y=lower_bout_midpoint.y, draw=True
)

lower_bout_centre_locating_circle = cs.Circle(
    centre=lower_bout_midpoint,
    edge=lower_bout_centre_locating_circle_edge,
    draw=True,
)
left_lower_bout_circle_centre = lower_bout_line.intersect_circle(
    circle=lower_bout_centre_locating_circle, how="left", draw=True
)
right_lower_bout_circle_centre = lower_bout_line.intersect_circle(
    circle=lower_bout_centre_locating_circle, how="right", draw=True
)
left_lower_bout_circle_edge = cs.Point(
    x=left_lower_bout_circle_centre.x - 4 * oncia,
    y=left_lower_bout_circle_centre.y,
    draw=True,
)
right_lower_bout_circle_edge = cs.Point(
    x=right_lower_bout_circle_centre.x + 4 * oncia,
    y=right_lower_bout_circle_centre.y,
    draw=True,
)
left_lower_bout_circle = cs.Circle(
    centre=left_lower_bout_circle_centre, edge=left_lower_bout_circle_edge, draw=True
)
right_lower_bout_circle = cs.Circle(
    centre=right_lower_bout_circle_centre, edge=right_lower_bout_circle_edge, draw=True
)

# Centre bounts a 5" circle 8" from origin
c_bout_line = cs.HorizontalLine(
    p=cs.Point(x=0, y=-1 * oncia, draw=True), mult=1000, draw=True
)
right_c_bout_centre_locating_circle_centre = cs.Point(
    x=8 * oncia, y=-1 * oncia, draw=True
)
left_c_bout_centre_locating_circle_centre = cs.Point(
    x=-8 * oncia, y=-1 * oncia, draw=True
)
right_c_bout_circle_edge = right_c_bout_centre_locating_circle_centre.offset(
    delta_x=-5 * oncia
)
left_c_bout_circle_edge = left_c_bout_centre_locating_circle_centre.offset(
    delta_x=+5 * oncia
)
right_c_bout_circle = cs.Circle(
    centre=right_c_bout_centre_locating_circle_centre,
    edge=right_c_bout_circle_edge,
    draw=True,
)
left_c_bout_circle = cs.Circle(
    centre=left_c_bout_centre_locating_circle_centre,
    edge=left_c_bout_circle_edge,
    draw=True,
)

# lower corners : draw three 6.5" circles centres on 4", 0.5", -5.5"
p05 = cs.Point(0, -0.5 * oncia, label='0.5"', draw=True)
p4 = centreline.intersect_circle(c4, label='4"', draw=True)
p_55 = centreline.intersect_circle(c55, how="bottom", label='5.5"', dy=-3, draw=True)

cr05 = cs.Circle(
    centre=p05,
    edge=p05.offset(delta_x=6.5 * oncia),
    draw=True,
)
cr4 = cs.Circle(
    centre=p4,
    edge=p4.offset(delta_x=6.5 * oncia),
    draw=True,
)
cr_55 = cs.Circle(
    centre=p_55,
    edge=p_55.offset(delta_x=6.5 * oncia),
    draw=True,
)

# all corner circles are 1"
bottom_lower_centre = cr_55.intersect_circle(other=cr05, how="right", draw=True)
bottom_upper_centre = cr_55.intersect_circle(other=cr4, how="right", draw=True)
bottom_lower_circle = cs.Circle(
    centre=bottom_lower_centre,
    edge=bottom_lower_centre.offset(delta_x=1 * oncia),
    draw=True,
    style={"stroke": "red"},
)
bottom_lower_circle = cs.Circle(
    centre=bottom_upper_centre,
    edge=bottom_upper_centre.offset(delta_x=1 * oncia),
    draw=True,
    style={"stroke": "red"},
)

# upper corners: 5.5" circles from -2,4,6

p_2 = centreline.intersect_circle(c2, how="bottom", draw=True)
p15 = origin.offset(delta_y=-1.5 * oncia, draw=True)
p6 = centreline.intersect_circle(c6, draw=True)

cr_2 = cs.Circle(
    centre=p_2, edge=p_2.offset(delta_x=5.5 * oncia), draw=True, style={"stroke": "red"}
)
cr15 = cs.Circle(
    centre=p15, edge=p15.offset(delta_x=5.5 * oncia), draw=True, style={"stroke": "red"}
)
cr6 = cs.Circle(
    centre=p6, edge=p6.offset(delta_x=5.5 * oncia), draw=True, style={"stroke": "red"}
)

top_upper_circle_centre = cr6.intersect_circle(other=cr15, how="right", draw=True)
bottom_upper_circle_centre = cr6.intersect_circle(other=cr_2, how="right", draw=True)

top_upper_circle = cs.Circle(
    centre=top_upper_circle_centre,
    edge=top_upper_circle_centre.offset(delta_x=1 * oncia),
    draw=True,
    style={"stroke": "red"},
)
bottom_upper_circle = cs.Circle(
    centre=bottom_upper_circle_centre,
    edge=bottom_upper_circle_centre.offset(delta_x=1 * oncia),
    draw=True,
    style={"stroke": "red"},
)

cs.render("out.svg")
