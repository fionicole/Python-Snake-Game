import random
from tkinter import *
from PIL import Image, ImageTk

# GAME SETTINGS
Game_width = 800
Game_height = 600
Speed = 120
Space_size = 50
Body_parts = 3
Snake_color = "#f445a6"
Food_color = "#a6f445"
Background_color = "#c3e5f5"

# WINDOW
window = Tk()
window.title("Snake game")
window.resizable(False, False)

score = 0
direction = "down"

label = Label(window, text=f"Score: {score}", font=("consolas", 40))
label.pack()

canvas = Canvas(window, bg=Background_color, height=Game_height, width=Game_width)
canvas.pack()

window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
seg_x = int((screen_width / 2) - (window_width / 2))
seg_y = int((screen_height / 2) - (window_height / 2))
window.geometry(f"{window_width}x{window_height}+{seg_x}+{seg_y}")

# CLOUD SYSTEM
cloud_images = []
cloud_objects = []
cloud_speeds = []

CLOUD_SPEED_FACTOR = 0.3

def load_clouds():
    global cloud_images
    cloud_files = [
        "assets/cloud1.jpg",
        "assets/cloud2.jpg",
        "assets/cloud3.jpg"
    ]
    for file in cloud_files:
        img = Image.open(file)
        img = img.resize((700, 700))
        tk_img = ImageTk.PhotoImage(img)
        cloud_images.append(tk_img)

def create_clouds():
    for i in range(3):
        seg_x = random.randint(0, Game_width)
        seg_y = random.randint(0, Game_height // 3)
        cloud = canvas.create_image(seg_x, seg_y, image=cloud_images[i], anchor="nw")
        cloud_objects.append(cloud)

        base_speed = random.uniform(0.1, 0.5)
        cloud_speeds.append(base_speed * CLOUD_SPEED_FACTOR)

def move_clouds():
    for i, cloud in enumerate(cloud_objects):
        canvas.move(cloud, cloud_speeds[i], 0)
        seg_x, seg_y = canvas.coords(cloud)
        if seg_x > Game_width:
            canvas.coords(cloud, -200, seg_y)
    window.after(30, move_clouds)

load_clouds()
create_clouds()
move_clouds()

# SNAKE
class Snake:
    def __init__(self):
        self.body_size = Body_parts
        self.coordinates = []
        self.squares = []

        for i in range(Body_parts):
            self.coordinates.append([0, 0])

        for seg_x, seg_y in self.coordinates:
            square = canvas.create_rectangle(
                seg_x, seg_y,
                seg_x + Space_size, seg_y + Space_size,
                fill=Snake_color, tag="snake"
            )
            self.squares.append(square)

# FOOD
class Food:
    def __init__(self):
        f_x = random.randint(0, (Game_width // Space_size) - 1) * Space_size
        f_y = random.randint(0, (Game_height // Space_size) - 1) * Space_size
        self.coordinates = [f_x, f_y]

        canvas.create_oval(
            f_x, f_y, f_x + Space_size, f_y + Space_size,
            fill=Food_color, tag="food"
        )

# GAME LOGIC
def next_turn(snake, food):
    seg_x, seg_y = snake.coordinates[0]

    if direction == "up":
        seg_y -= Space_size
    elif direction == "down":
        seg_y += Space_size
    elif direction == "left":
        seg_x -= Space_size
    elif direction == "right":
        seg_x += Space_size

    snake.coordinates.insert(0, (seg_x, seg_y))

    square = canvas.create_rectangle(
        seg_x, seg_y, seg_x + Space_size, seg_y + Space_size,
        fill=Snake_color
    )

    snake.squares.insert(0, square)

    if seg_x == food.coordinates[0] and seg_y == food.coordinates[1]:
        global score
        score += 1
        label.config(text=f"Score: {score}")
        canvas.delete("food")
        food = Food()
    else:
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    if check_collisions(snake):
        game_over()
    else:
        window.after(Speed, lambda: next_turn(snake, food))

def change_direction(new_direction):
    global direction
    if new_direction == "left" and direction != "right":
        direction = new_direction
    elif new_direction == "right" and direction != "left":
        direction = new_direction
    elif new_direction == "up" and direction != "down":
        direction = new_direction
    elif new_direction == "down" and direction != "up":
        direction = new_direction

def check_collisions(snake):
    seg_x, seg_y = snake.coordinates[0]

    if seg_x < 0 or seg_x >= Game_width or seg_y < 0 or seg_y >= Game_height:
        return True

    for body_part in snake.coordinates[1:]:
        if seg_x == body_part[0] and seg_y == body_part[1]:
            return True

    return False

def game_over():
    canvas.delete(ALL)
    canvas.create_text(canvas.winfo_width() / 2,canvas.winfo_height() / 2,font=("consolas", 70),
        text="GAME OVER",
        fill="red",
        tag="gameover" )

window.bind("<Left>",  lambda event: change_direction("left"))
window.bind("<Right>", lambda event: change_direction("right"))
window.bind("<Up>",    lambda event: change_direction("up"))
window.bind("<Down>",  lambda event: change_direction("down"))

snake = Snake()
food = Food()
next_turn(snake, food)

window.mainloop()