#Just wanted to note this is in python not java and to explain it a little
"""This represents a system where the track/path that feeds balls 
to the launch mechanisism flicks some back through it using a 
series of ramps and other mechanical mechanisms this would 
allow it to sort the colors whilst not seperating the balls 
from the system in a complex way"""


import random
import time
p = 1
g = 0
sorting = 0
#first, second, and third are the pattern which would be random during a challenge but here you can set them
first = 1
second = 1
third = 0
correct = True
balls = [random.randint(0,1), random.randint(0,1), random.randint(0,1), random.randint(0,1), random.randint(0,1), random.randint(0,1)]
while correct == True:
  if balls[0] != first:
    #The ball is removed from its current position and sent back to the start of the line of balls being stored
    sorting = balls[0]
    balls.pop(0)
    balls.append(sorting)
  if balls[1] != second:
    #The ball is removed from its current position and sent back to the start of the line of balls being stored
    sorting = balls[1]
    balls.pop(1)
    balls.append(sorting)
  if balls[2] != third:
    #The ball is removed from its current position and sent back to the start of the line of balls being stored
    sorting = balls[2]
    balls.pop(2)
    balls.append(sorting)
  if balls[0] == first and balls[1] == second and balls[2] == third:
    correct = 0
    print(first,second,third)
    print(balls)
    #the pops here represent the balls being launched
    balls.pop(0)
    balls.pop(0)
    balls.pop(0)
    print(balls)
