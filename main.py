from multiprocessing.connection import answer_challenge

import pandas as pd
import turtle

screen = turtle.Screen()
screen.title("US STATE GAME")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)


score  = 0
data = pd.read_csv("50_states.csv")
all_state = data.state.to_list()
guess_state = []
while len(guess_state) < 50:
    user_guessed_= screen.textinput(title=f"{score}/50 States",prompt="Whats another state name").capitalize()
    user_guessed = user_guessed_.replace(" ", "")



    if user_guessed == "Exit":
        remaining_states = [state for state in all_state if state not in guess_state]

        df = pd.DataFrame(remaining_states)
        df.to_csv("states_to_learn.csv")
        break

    if user_guessed in all_state:
        score += 1
        guess_state.append(user_guessed)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == user_guessed]
        t.goto(state_data.x.item(),state_data.y.item())
        t.write(user_guessed)




screen.exitonclick()



