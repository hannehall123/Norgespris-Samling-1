import turtle 
import numpy as np

t= turtle.Turtle()

lengde_liste = [1,4,1,4]
lengde_liste= np.array(lengde_liste)
lengde_liste = lengde_liste*60

t.speed(1)

print("Starter tegningen") 

def draw_fagskole_blomst(lengde_list, speed=10):
    t= turtle.Turtle
    t.speed(speed)
    t.right(20)
    
    for i in range(10):
     t.right(20)
    for lengde in lengde_liste:
        t.forward(lengde)
        t.right(90)

    print("loop er ferideferdig")
    t.left(180)
    t.forward(10)

    t.right(60)
    for lengde in lengde_liste:
        t.forwa#rd(lengde)
        t.left(90)

    t.forward(60+20)

    screen_matrix = turtle.Screen()
    screen_matrix.setup(with=1200, height=900)

    t.goto(-600,450)
    start_pos = (-600, 450)
    start_X = -600
    start_y = 400

    t.speed(1)

    for i in range (4):
        if i == 0:
            start_y = start_y-100
        else:
            start_y=start_y-10
        print("Start_y er nå:", start_y)

        for j in range(6):
         t.speed(10)
         if(j==0):
            start_x = start_x + 100
         else:
            start_x =start_x + 200

            t.goto (start_x + 100, start_y)




turtle.extionclick()
