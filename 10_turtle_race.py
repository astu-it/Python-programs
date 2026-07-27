import turtle
import time
import random


width, height = 600, 700
colors=['red','green','yellow','pink','blue','cyan','orange','black','grey','purple']

def get_number_of_racers():
    racers=0
    while True:
        racers=input(("Enter the number of racers(2-10): "))
        if racers.isdigit():
            racers=int(racers)

        elif racers.lower()=="q":
            break

        else:
            print("Please enter a valid numeric value!")
            continue

        if 2<=racers<=10:
            return racers
        else:
            print("The numner is not between(2-10), Try Again!")


def race(color):
    turtles=create_turtles(color)

    while True:
        for racer in turtles:
            distance=random.randrange(1,20)
            racer.forward(distance)

            x,y=racer.pos()
            if y>=height//2-10:
                return color[turtles.index(racer)]


def create_turtles(color):
    turtles=[]
    spacingx=width//(len(color)+1)
    for i, colour in enumerate(color):
        racer=turtle.Turtle()
        racer.color(colour)
        racer.shape("turtle")
        racer.left(90)
        racer.penup()
        racer.setpos(-width//2+ (i+1)* spacingx, -height//2 +20)
        racer.pendown()
        turtles.append(racer)

    return turtles


def init_turtle():
    screen=turtle.Screen()
    screen.setup(width, height)
    screen.title("Turtle Race Tutorial!")


racers=get_number_of_racers()
print(racers)
init_turtle()
random.shuffle(colors)
color=colors[:racers]
print(color)


winner=race(color)
print("The winner is the turtle with color: ", winner)
turtle.done()