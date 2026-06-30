from turtle import Turtle, Screen


screen = Screen()
screen.setup(width= 600, height= 600)
screen.bgcolor("blue")
screen.title("Snake Game")

starting_postions = [(0,0), (-20,0), (-40,0)]
for postion in starting_postions:
    new_segment = Turtle("square")
    new_segment.color("lightgreen")
    new_segment.goto(postion)
# segment_1 = Turtle("square")
# segment_1.color("lightgreen")

# segment_2 = Turtle("square")
# segment_2.color("lightgreen")
# segment_2.goto(-20,0)
# segment_3 = Turtle("square")
# segment_3.color("lightgreen")
# segment_3.goto(-40,0)


screen.exitonclick()