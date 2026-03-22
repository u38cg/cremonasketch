import cremonasketch as cs

origin = cs.Point(label="Origin", x=0.0, y=0.0)
assert origin.x == 0.0
assert origin.y == 0.0
assert str(origin) == "Point Origin (0.0, 0.0)"

point = cs.Point(label="p", x=3.0, y=4.0, draw=False, style={"test_update": "updated"})
assert not point.draw
assert point.style["test_update"] == "updated"
assert point.x == 3
assert point.y == 4
assert point.label == "p"
assert point.distance(origin) == 5.0
assert origin.distance(point) == 5.0
assert str(point) == "Point p (3.0, 4.0)"
# remove the style update:
point.style = cs.point_style
assert (
    str(point.elements()[0])
    == '<text class="label-text" x="3.0" y="4.0" dx="-0.2" dy="0.2">p</text>'
)
assert (
    str(point.elements()[1])
    == '<circle stroke="red" stroke-width="0.1" cx="3.0" cy="4.0" r="0.5" fill="red"/>'
)

circle = cs.Circle(
    label="circle",
    centre=origin,
    edge=point,
    draw=False,
    style={"test_update": "updated"},
)


print("tests complete: no errors raised")
