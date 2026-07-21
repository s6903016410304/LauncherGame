import tkinter as tk
from tkinter import messagebox
import random

# ----------------------------
# ตั้งค่าหน้าต่าง
# ----------------------------
WIDTH = 500
HEIGHT = 500
CELL_SIZE = 20
SPEED = 120

root = tk.Tk()
root.title("Snake Game")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

score = 0

score_label = tk.Label(
    root,
    text="Score: 0",
    font=("Arial", 14, "bold")
)
score_label.pack()

# ----------------------------
# ตัวแปรเกม
# ----------------------------
snake = [(100, 100)]
direction = "Right"

food = (
    random.randrange(0, WIDTH, CELL_SIZE),
    random.randrange(0, HEIGHT, CELL_SIZE)
)

# ----------------------------
# วาดเกม
# ----------------------------
def draw():
    canvas.delete("all")

    # อาหาร
    canvas.create_oval(
        food[0],
        food[1],
        food[0] + CELL_SIZE,
        food[1] + CELL_SIZE,
        fill="red"
    )

    # งู
    for x, y in snake:
        canvas.create_rectangle(
            x,
            y,
            x + CELL_SIZE,
            y + CELL_SIZE,
            fill="lime",
            outline="green"
        )

# ----------------------------
# Game Over
# ----------------------------
def game_over():
    again = messagebox.askyesno(
        "Game Over",
        f"Game Over!\n\nScore : {score}\n\nเล่นอีกครั้งไหม?"
    )

    if again:
        restart()
    else:
        root.destroy()

# ----------------------------
# รีสตาร์ท
# ----------------------------
def restart():
    global snake, direction, food, score

    snake = [(100, 100)]
    direction = "Right"
    score = 0

    score_label.config(text="Score: 0")

    food = (
        random.randrange(0, WIDTH, CELL_SIZE),
        random.randrange(0, HEIGHT, CELL_SIZE)
    )

    move()

# ----------------------------
# เคลื่อนที่
# ----------------------------
def move():
    global food, score

    x, y = snake[0]

    if direction == "Up":
        y -= CELL_SIZE

    elif direction == "Down":
        y += CELL_SIZE

    elif direction == "Left":
        x -= CELL_SIZE

    elif direction == "Right":
        x += CELL_SIZE

    # ชนกำแพง
    if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
        game_over()
        return

    # ชนตัวเอง
    if (x, y) in snake:
        game_over()
        return

    snake.insert(0, (x, y))

    # กินอาหาร
    if (x, y) == food:

        score += 1

        score_label.config(text=f"Score: {score}")

        while True:
            new_food = (
                random.randrange(0, WIDTH, CELL_SIZE),
                random.randrange(0, HEIGHT, CELL_SIZE)
            )

            if new_food not in snake:
                food = new_food
                break

    else:
        snake.pop()

    draw()

    root.after(SPEED, move)

# ----------------------------
# ควบคุม
# ----------------------------
def change_direction(event):
    global direction

    key = event.keysym

    if key == "Up" and direction != "Down":
        direction = "Up"

    elif key == "Down" and direction != "Up":
        direction = "Down"

    elif key == "Left" and direction != "Right":
        direction = "Left"

    elif key == "Right" and direction != "Left":
        direction = "Right"

root.bind("<Key>", change_direction)

# ----------------------------
# เริ่มเกม
# ----------------------------
draw()
move()

root.mainloop()