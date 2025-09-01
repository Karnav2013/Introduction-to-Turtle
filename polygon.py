import turtle
turtle.Screen().bgcolor("yellow")
turtle.Screen().setup(400,400)
polygon = turtle.Turtle()

num_sides = 6
side_length = 40
angle = 360.0 / num_sides
for _ in range(num_sides):
    polygon.forward(side_length)
    polygon.right(angle)

turtle.done()