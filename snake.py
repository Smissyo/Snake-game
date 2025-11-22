from turtle import Turtle, Screen

STARTING_POSITION=[(0,0),(-20,0),(-40,0)]
MOVE=20
UP =90
DOWN=270
LEFT = 180
RIGHT = 0

DIFFICULTY_SPEEDS = {
    "Easy": 0.2,   
    "Medium": 0.1, 
    "Hard": 0.05   
}
class Snake():

    def __init__(self):
        self.segments=[]
        self.create_snake()
        self.head=self.segments[0]

    

    def create_snake(self):
        for s_p in STARTING_POSITION:
            self.add_segment(s_p)

    def add_segment(self,s_p):
        segment=Turtle("square")
        segment.color("white")
        segment.penup()
        segment.goto(s_p)
        self.segments.append(segment)

    def extend(self):
        self.add_segment(self.segments[-1].position())


    def move(self):
        for seg_num in range(len(self.segments)-1,0,-1):
            new_x=self.segments[seg_num-1].xcor()
            new_y=self.segments[seg_num-1].ycor()
            self.segments[seg_num].goto(new_x,new_y)
        self.head.forward(MOVE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() !=UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() !=RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() !=LEFT:
            self.head.setheading(RIGHT)
        
    

