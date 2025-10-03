
import turtle

import pandas



screen = turtle.Screen()
image="blank_states_img.gif"
turtle.addshape(image)
turtle.shape(image)

data=pandas.read_csv("50_states.csv")
states=data.state.to_list()

guessed_states=[]
while len(guessed_states)<50:
    answer=screen.textinput(title=f"{len(guessed_states)}/50 correct states",
                            prompt="Enter the state "
                                                           "name?").title()
    if answer=="Exit":
        states_to_learn=[]
        for state in states:
            if state not  in guessed_states:
                states_to_learn.append(state)

        new_states=pandas.DataFrame(states_to_learn)
        new_states.to_csv("states_to_learn.csv")
        break

    else:
        guessed_states.append(answer)
        correct_answer=data[data.state==answer]
        t = turtle.Turtle()
        t.penup()
        t.hideturtle()
        x_cord=int(correct_answer.x.iloc[0])
        y_cord=int(correct_answer.y.iloc[0])
        t.goto(x_cord,y_cord)
        t.write(answer)
