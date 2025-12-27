def star(a,b):
    penup()
    goto(a,b)
    pendown()
    color('white')
    begin_fill()
    for i in range(5):
        forward(5)
        left(144)
    end_fill()



def window():
    color('yellow')
    begin_fill()
    for i in range(4):
        forward(50)
        left(90)
    end_fill()


def dom():
    color('black')
    begin_fill()
    for i in range(2):
        left(90)
        forward(300)
        left(90)
        forward(150)
    end_fill()
    


from turtle import *
speed(0)
color('darkblue')
penup()
goto(250,0)
pendown()
begin_fill()
for i in range(2):
    left(90)
    forward(250)
    left(90)
    forward(500)
for i in range(2):
    right(90)
    forward(250)
    right(90)
    forward(500)
end_fill()

penup()
goto(-100,-200)
pendown()
dom()

penup()
a=-170
b=20
for i in range(2):
    goto(a,b)
    a-=70
    b-=70
    window()
penup()
goto(-170,-120)
pendown()
window()


color('black')
penup()
goto(-300,-200)
pendown()
begin_fill()
for i in range(2):
    forward(500)
    right(90)
    forward(100)
    right(90)
end_fill()

penup()
goto(200,-300)
pendown()
dom()

penup()
a=135
b=-80
for i in range(2):
    goto(a,b)
    a-=70
    b-=60
    window()
    

penup()
goto(150,150)
pendown()
color('white')
begin_fill()
circle(50)
end_fill()

#penup()
#goto(150,-100)
#pendown()

penup()
goto(-100,-200)
pendown()
color('black')
#left(90)
begin_fill()
forward(100)
left(120)
forward(50)
left(60)
forward(100)
left(90)
forward(50)
end_fill()

star(120,110)
star(0,0)
star(-200,200)
star(-50,-80)
star(-30,160)
star(180,50)

exitonclick()
hideturtle()
