from turtle import Turtle , Screen
import random as r
is_race = False

colours = ["red","blue","yellow","green","purple","pink"]
screen = Screen()
screen.setup(width=500,height=400)
user_bet = screen.textinput(title="make your bet",prompt="which turtle will win the race enter a color :").lower()
y_positions = [-70,-40,-10,20,50,80]
all_tims = []
for turleindex in range(0,6) :

    new_turt = Turtle("turtle")
    new_turt.penup()
    new_turt.fillcolor(colours[turleindex])
    new_turt.goto(x=-238,y=y_positions[turleindex])
    all_tims.append(new_turt)

if user_bet :
    is_race = True


while is_race:
    for tim in all_tims:
        if tim.xcor() >= 230 :
            is_race = False
            win_color = tim.fillcolor()
            if win_color == user_bet :
                print(f"youve won the {win_color} is winner")
            else :
                print(f"youve lost the {win_color} is winner")
        rand_distance = r.randint(0,10)
        tim.forward(rand_distance)






screen.exitonclick()