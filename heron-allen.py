import cremonasketch as cs

# This is the method of drawing an outline given in Heron-Allen's "Violin-making as it is and was".
# (we're only drawing a half-outline here)

# Draw a perpendicular line down the middle of a sheet of paper or of the flat side of the piece of wood intended
# for the back, of the exact length required for the body of the instrument [modern standard: 356mm, or for inside
# template 348.5mm] (without the button b, Fig. 79), and divide it into 72 equal parts, as shown in the figure.
# This must be done with the greatest accuracy, for on it depends the correctness of the whole. Then intersect this
# perpendicular, by 20 horizontal lines at the points named below.

# The entire outline is describe in these 72nds of the overall length, so we will set that as our unit:

PART = 348.5 / 72

cs.ORIGIN.label = "b"
cs.ORIGIN.paint()

# The points of the horizontal lines
horizontal_line_distances = {
    "A": 8,
    "B": 14,
    "C": 16,
    "D": 20,
    "E": 21.25,
    "F": 22,
    "G": 23,
    "H": 27,
    "I": 28,
    "K": 31,
    "L": 33,
    "M": 34,
    "N": 37,
    "O": 39,
    "P": 40,
    "Q": 44.25,
    "R": 48,
    "S": 55,
    "T": 56,
    "V": 65,
}

horizontal_lines = {}
horizontal_line_points = {}

for key in horizontal_line_distances:
    horizontal_line_points[key] = cs.Point(0, horizontal_line_distances[key] * PART)
    horizontal_lines[key] = cs.HorizontalLine(
        label=key, p=horizontal_line_points[key], draw=True
    )

# This being done, open the compasses to an extent of 9 parts of the perpendicular, and describe the
# two arcs a a from the point b. Then place the compasses on the point 24, and opening them to b, draw the curve a b a.

aa = cs.Circle(
    label="aa", centre=cs.ORIGIN, edge=cs.ORIGIN.offset(delta_x=9 * PART), draw=True
)
aba = cs.Circle(label="aba", centre=cs.Point(0, 24 * PART), edge=cs.ORIGIN, draw=True)
a = aa.intersect_circle(other=aba, how="right")
ab_arc = cs.CircleArc(
    centre=cs.Point(0, 24 * PART), edge=cs.ORIGIN, p2=a, p1=cs.ORIGIN, draw=True
)

# Next set off 2 parts c, on each side of the perpendicular, on the horizontal line C. Place the compasses on the
# point c, and opening them to a, draw the curves d d, from a to the horizontal line A.

cc = cs.Circle(
    label="cc",
    centre=horizontal_line_points["C"],
    edge=horizontal_line_points["C"].offset(delta_x=2 * PART),
    draw=True,
)
c = horizontal_lines["C"].intersect_circle(circle=cc, how="right", draw=True)
c_a = cs.Circle(centre=c, edge=a, draw=True)
c_a_intersect_A = horizontal_lines["A"].intersect_circle(
    circle=c_a, how="right", draw=True
)
a_A_arc = cs.CircleArc(centre=c, edge=a, p1=a, p2=c_a_intersect_A, draw=True)

# Now set off one part e, on each side of the perpendicular on the line B. Place the compasses on these points, and
# opening them to the line A, where the curve e ends, draw the curves f from the line A to that of D. This completes
# the draught of the upper portion of the instrument without the corners.

ee = cs.Circle(
    label="ee",
    centre=horizontal_line_points["B"],
    edge=horizontal_line_points["B"].offset(delta_x=1 * PART),
    draw=True,
)
e = horizontal_lines["B"].intersect_circle(circle=ee, how="right", draw=True)
c_e = cs.Circle(centre=e, edge=c_a_intersect_A, draw=True)
d = horizontal_lines["D"].intersect_circle(circle=c_e, how="right", draw=True)
arc_AD = cs.CircleArc(centre=e, edge=d, p2=d, p1=c_a_intersect_A, draw=True)

# For the middle or narrow portion proceed thus:— On the horizontal line L set off 11 ⅓  parts from the perpendicular
# to the point g; and then 11 other parts, from g to h, from which latter point draw the curve from the line L to that of P.

g = horizontal_line_points["L"].offset(delta_x=11.33333 * PART, label="g", draw=True)
h = g.offset(delta_x=11 * PART, label="h", draw=True)
g_circle = cs.Circle(centre=h, edge=g, draw=True)
g_c_intersect_P = horizontal_lines["P"].intersect_circle(
    circle=g_circle, how="left", draw=True
)
arc_LP = cs.CircleArc(centre=h, edge=g, p1=g_c_intersect_P, p2=g, draw=True)

# Next set off 23 ¾ parts on the line K, from the perpendicular to k; open the compasses to the point where the curve i
# intersects the line M, and draw the curve from the line M to that of H. The little angle formed by the curves between
# the lines L and M, must be worked off so as to bring the sides into proper shape.

k = horizontal_line_points["K"].offset(delta_x=23.75 * PART, label="k", draw=True)
iM = horizontal_lines["M"].intersect_circle(circle=g_circle, how="left", draw=True)
circle_k = cs.Circle(centre=k, edge=iM, draw=True)
iH = horizontal_lines["H"].intersect_circle(circle=circle_k, how="left", draw=True)
arc_MH = cs.CircleArc(centre=k, edge=iM, p2=iH, p1=iM, draw=True)

# The lower portion is obtained as follows : Open the compasses 11 parts, and describe the two arcs v v from the point r r.
# Then place the compasses on the point 35 and opening them to r r, draw the curve v w v.

r = cs.ORIGIN.offset(delta_y=72 * PART, draw=True)

cs.render("out.svg")
