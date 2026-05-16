import turtle  #importing library
turtle.Screen().bgcolor("red")
turtle.Screen().setup(150,270)
square = turtle.Turtle()  #defined variable

num_sides = 4 #variable
side_length = 60
angle = 360.0 / num_sides
#iterate loop for total number of side
for i in range(num_sides):
    square.forward(side_length)
    square.right(angle)

turtle.done()