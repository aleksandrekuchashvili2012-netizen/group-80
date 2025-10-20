from turtle import begin_fill, color, down, end_fill, exitonclick, forward, goto, left, pendown, penup, right, speed, width


print("hello world")
print("aleksandre kuchashvili")

#we want to paint a house


#step 1: draw a square

speed(30)
width(7)
color("purple")
forward(200)
left(90)

forward(200)
left(90)

forward(200)
left(90)

forward(200)
left(90)
#end of square

#drawing a door


forward(70)
color("yellow")
begin_fill()
left(90)
forward(120)     #height of the door
right(90)
forward(60)
right(90)
forward(120)
end_fill()

penup()
goto(200, 200)
pendown()

color("red")
begin_fill()
right(150)
forward(200)
left(120)
forward(200)
end_fill()

right(100)


# drawing a window


color("black")



penup()
goto(20,160)
pendown()

right(145)
forward(30)

right(90)
forward(35)

right(90)
forward(30)

right(90)
forward(30)


# right window

penup()
goto(180,160)
pendown()

right(-95)
forward(30)

right(-90)
forward(35)

right(-95)
forward(30)


right(-90)
forward(35)

exitonclick()