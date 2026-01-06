import turtle
import random

# Screen
turtle_board = turtle.Screen()
turtle_board.bgcolor("lightgreen")
turtle_board.title("Catch The Turtle")
turtle_board.setup(width=800, height=600)
turtle_board.tracer(0)

# Add shape
turtle_board.addshape("turtle.png")
# Score
score = 0
scoreText = turtle.Turtle()
scoreText.hideturtle()
scoreText.penup()
scoreText.color("blue")
scoreText.goto(0, 260)

# Time
time_left = 20
timeText = turtle.Turtle()
timeText.hideturtle()
timeText.penup()
timeText.color("black")
timeText.goto(0, 230)

# Target turtle
target = turtle.Turtle()
target.shape("turtle.png")
target.shapesize(1, 1)
target.penup()
target.speed(0)

def move_target():
    x = random.randint(-350, 350)
    y = random.randint(-200, 200)
    target.goto(x, y)

def hit(x, y):
    global score
    if time_left > 0:
        score += 1

def auto_move():
    if time_left > 0:
        move_target()
        turtle_board.update()
        turtle_board.ontimer(auto_move, 500)  # 0.5 saniye


target.onclick(hit)

def update_hud():
    global time_left

    scoreText.clear()
    timeText.clear()

    scoreText.write(f"Score : {score}", align="center", font=("Courier", 18, "bold"))
    timeText.write(f"Time : {time_left}", align="center", font=("Courier", 18, "bold"))

    turtle_board.update()

    if time_left > 0:
        time_left -= 1
        turtle_board.ontimer(update_hud, 1000)
    else:
        game_over()

def game_over():
    target.hideturtle()
    over = turtle.Turtle()
    over.hideturtle()
    over.penup()
    over.color("red")
    over.write("GAME OVER", align="center", font=("Courier", 36, "bold"))
    turtle_board.update()

# Start
move_target()
auto_move()
update_hud()

turtle.mainloop()
