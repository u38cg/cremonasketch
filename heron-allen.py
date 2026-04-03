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
    horizontal_line_points[key] = cs.Point(
        0, horizontal_line_distances[key] * PART, draw=True
    )
    horizontal_lines[key] = cs.HorizontalLine(
        label=key, p=horizontal_line_points[key], dx=-0.5, dy=1, draw=True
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
circle_r = cs.Circle(label="rr", centre=r, edge=r.offset(delta_x=11 * PART), draw=True)
circle_35 = cs.Circle(
    label="bottom arc", centre=cs.ORIGIN.offset(delta_y=36 * PART), edge=r, draw=True
)
intersect_r_35 = circle_35.intersect_circle(circle_r, how="right", draw=True)
arc_vw = cs.CircleArc(
    centre=cs.ORIGIN.offset(delta_y=36 * PART),
    edge=r,
    p1=intersect_r_35,
    p2=r,
    draw=True,
)

# Next set off 6 parts x on each side of the perpendicular on the line S. Place the compasses on the point x, and
# opening them to v, draw the curves y y from v to the line V.

x = horizontal_line_points["S"].offset(delta_x=6 * PART, draw=True)
circle_x = cs.Circle(centre=x, edge=intersect_r_35, draw=True)
intersect_x_V = horizontal_lines["V"].intersect_circle(circle_x, how="right", draw=True)
arc_x_V = cs.CircleArc(
    centre=x, edge=intersect_x_V, p1=intersect_x_V, p2=intersect_r_35, draw=True
)
# Now set off 4 parts z on each side of the perpendicular on the line T.  Place the compasses on these points, and
# opening them to the line V, where the curve y ends, draw the curves a a from the line V to that of R.

z = horizontal_line_points["T"].offset(delta_x=4 * PART, draw=True)
circle_z = cs.Circle(centre=z, edge=intersect_x_V, draw=True)
intersect_x_R = horizontal_lines["R"].intersect_circle(circle_z, how="right", draw=True)
arc_z_V = cs.CircleArc(
    centre=z, edge=intersect_x_R, p1=intersect_x_R, p2=intersect_x_V, draw=True
)

# For the upper corners, set off 24 ½  parts on the line G, from the perpendicular to o, and placing the
# compasses on this point, open them to the line D, where the curve f ends, and draw the curve from the line d
# to that of F.

o = horizontal_line_points["G"].offset(delta_x=24.5 * PART, draw=True)
circle_o = cs.Circle(centre=o, edge=d, draw=True)
intersect_x_F = horizontal_lines["F"].intersect_circle(
    circle=circle_o, how="left", draw=True
)
arc_o_F = cs.CircleArc(centre=o, edge=d, p1=intersect_x_F, p2=d, draw=True)

# Then on the line I set off 14 ⅔ parts from the perpendicular to m.  Place the compasses on this point, and
# opening them to line H where the curve ends, draw the curve from the line H to s.

m = horizontal_line_points["I"].offset(delta_x=14.6666667 * PART, draw=True)
circle_m = cs.Circle(centre=m, edge=iH, draw=True)

# The instructions are slightly out of order here as we haven't located s yet, but we look ahead
# and see that s is on the circle 16 1/3 parts from point 20 (D).

circle_s = cs.Circle(
    centre=horizontal_line_points["D"],
    edge=horizontal_line_points["D"].offset(delta_x=16.3333333 * PART),
    draw=True,
)
intersect_m_s = circle_s.intersect_circle(other=circle_m, how="right", draw=True)
arc_m_s = cs.CircleArc(centre=m, edge=iH, p1=iH, p2=intersect_m_s, draw=True)

# Now on the line E set off 22 parts from the perpendicular to q. Place the compasses on this
# point, and opening them to where the curve meets the line F, draw the curve from the line F to s.
# Again place the compasses on the point 20, and opening them 16 ⅓ parts mark off the length of the
# corners s s.

q = horizontal_line_points["E"].offset(delta_x=22 * PART, draw=True)
circle_q = cs.Circle(centre=q, edge=intersect_x_F, draw=True)
intersect_q_s = circle_q.intersect_circle(other=circle_s, how="bottom", draw=True)
arc_F_q = cs.CircleArc(
    centre=q, edge=intersect_x_F, p1=intersect_q_s, p2=intersect_x_F, draw=True
)
top_corner_arc = cs.CircleArc(
    centre=horizontal_line_points["D"],
    edge=horizontal_line_points["D"].offset(delta_x=16.3333333 * PART),
    p2=intersect_m_s,
    p1=intersect_q_s,
    draw=True,
)

# For the lower corners set off 24 parts on the line Q from the perpendicular to b b, and,
# placing the compasses on this point, open them to the line R, where the curve a a ends, and
# draw the curve from the line R to d d.

# Again d has not yet been specified but it is a circle on the point 49, radius 19 ¾ parts

d = cs.ORIGIN.offset(delta_y=49 * PART, draw=True)
circle_d = cs.Circle(
    label="d", centre=d, edge=d.offset(delta_x=19.75 * PART), draw=True
)
b = horizontal_line_points["Q"].offset(delta_x=24 * PART, draw=True)
circle_b = cs.Circle(label="b", centre=b, edge=intersect_x_R, draw=True)
intersect_b_d = circle_d.intersect_circle(other=circle_b, how="left", draw=True)
arc_b_x = cs.CircleArc(
    centre=b, edge=intersect_x_R, p2=intersect_b_d, p1=intersect_x_R, draw=True
)

# Then on the line N set off 16 ½ parts from the perpendicular to t.  Place the compasses
# on this point, and, opening them to where the curve meets the line p, draw the curve from
# the last-named line to d d.

t = horizontal_line_points["N"].offset(delta_x=16.5 * PART, draw=True)
circle_t = cs.Circle(centre=t, edge=g_c_intersect_P, draw=True)
intersect_d_t = circle_t.intersect_circle(other=circle_d, how="right", draw=True)
arc_P_d = cs.CircleArc(
    centre=t, edge=g_c_intersect_P, p2=g_c_intersect_P, p1=intersect_b_d, draw=True
)

# Lastly, place the compasses on the point 49, and, opening them 19 ¾ parts, mark off
# the length of the corners d d, d d. This completes the entire model, and the belly
# can now be marked from the back thus traced.

bottom_corner_arc = cs.CircleArc(
    centre=d, edge=intersect_b_d, p2=intersect_b_d, p1=intersect_d_t, draw=True
)

centreline = cs.Line(p1=r, p2=cs.ORIGIN, draw=True)

cs.render("out.svg", min_x=-20, min_y=-10, width=150, height=370)
