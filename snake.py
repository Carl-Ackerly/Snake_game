from turtle import Turtle

class Snake:
    def __init__(self):
        self.starting_postions = [(0,0), (-20,0), (-40,0)]
        self.segments = []


        for postion in self.starting_postions:
            new_segment = Turtle("square")
            new_segment.color("lightgreen")
            new_segment.penup()
            new_segment.goto(postion)
            self.segments.append(new_segment)

    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.segments[0].forward(20)  