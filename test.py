from tkinter import Tk, Canvas, PhotoImage, Button
from random import randint

def startGame():
    """Start the game by destroying the start screen and initializing the game."""
    canvas.pack()
    startScreen.destroy()
    initializeGame()

def initializeGame():
    """Initialize the main game loop and components."""
    global rocket, score_text, level_text, keys_pressed, time, gameRunning, levelTimer, level, obstacleSpeed 

    # Place the rocket image
    rocket = canvas.create_image(200, 550, image=rocketImg, anchor="center")

    # Initialize game variables
    keys_pressed = set()
    time = 0
    score_text = canvas.create_text(200, 250, text=f"Timer: {time}s", fill="white", font=("Arial", 20))
    gameRunning = True
    levelTimer = 1000
    level = 0
    level_text = canvas.create_text(50, 20, text=f"Level: {level}", fill="white", font=("Arial", 20))
    obstacleSpeed = 10  

    # Bind key events
    window.bind("<KeyPress>", key_press)
    window.bind("<KeyRelease>", key_release)

    # Start game loops
    spawnObstacle()
    checkCollision()
    updateScore()
    updateLevel()
    move_rocket()

def move_rocket():
    """Continuously move the rocket based on pressed keys."""
    if gameRunning:
        x1, y1, x2, y2 = canvas.bbox(rocket)
        if "Left" in keys_pressed and x1 > 0:
            canvas.move(rocket, -5, 0)
        if "Right" in keys_pressed and x2 < 400:
            canvas.move(rocket, 5, 0)  
        if "Up" in keys_pressed and y1 > 0:
            canvas.move(rocket, 0, -5) 
        if "Down" in keys_pressed and y2 < 600:
            canvas.move(rocket, 0, 5) 
        window.after(20, move_rocket)

def key_press(event):
    keys_pressed.add(event.keysym)

def key_release(event):
    if event.keysym in keys_pressed:
        keys_pressed.remove(event.keysym)

def spawnObstacle():
    if gameRunning:
        createObstacle()
        window.after(levelTimer, spawnObstacle)

def createObstacle():
    """Create an obstacle at a random position."""
    startPosition = randint(0, 350)
    obstacleList = [asteroid1, asteroid2, alien]
    randObstacle = randint(0, 2)
    obstacle = canvas.create_image(startPosition, 0, image=obstacleList[randObstacle], anchor="nw")
    moveObstacle(obstacle)

def moveObstacle(obstacle):
    if gameRunning:
        canvas.move(obstacle, 0, obstacleSpeed)
        if canvas.coords(obstacle)[1] < 600:
            window.after(60, moveObstacle, obstacle)
        else:
            canvas.delete(obstacle)

def checkCollision():
    global gameRunning
    x1, y1, x2, y2 = canvas.bbox(rocket)
    overlapping = canvas.find_overlapping(x1, y1, x2, y2)
    for item in overlapping:
        if item != rocket:
            canvas.create_text(200, 300, text="Game Over", fill="red", font=("Arial", 60))
            gameRunning = False
            return 
    if gameRunning:
        window.after(50, checkCollision)

def updateScore():
    global time
    if gameRunning:
        time += 1
        canvas.itemconfig(score_text, text=f"Timer: {time}s")
        window.after(1000, updateScore)

def updateLevel():
    global level, obstacleSpeed, levelTimer
    if gameRunning:
        level += 1
        canvas.itemconfig(level_text, text=f"Level: {level}")
        if level == 2:
            obstacleSpeed = 15
            levelTimer = 800
        elif level == 3:
            obstacleSpeed = 20
            levelTimer = 600
        elif level == 4:
            obstacleSpeed = 25
            levelTimer = 500
        elif level == 5:
            obstacleSpeed = 30
            levelTimer = 400
        elif level == 6:
            obstacleSpeed = 35
            levelTimer = 350
        elif level > 6:
            return
        window.after(10000, updateLevel)

# Main window setup
window = Tk()
window.title("Dodge Dash")

canvas = Canvas(window, width=400, height=600, bg="black")

# Start screen canvas
startScreen = Canvas(window, width=400, height=600, bg="white")
startScreen.pack()
startScreen.create_text(200, 250, text="Dodge Dash", fill="white", font=("Arial", 40))
startButton = Button(window, text="Start", font=("Arial", 20), command=startGame)
startScreen.create_window(200, 350, window=startButton)

# Load obstacle images
asteroid1 = PhotoImage(file="asteroid1.png")
asteroid2 = PhotoImage(file="asteroid2.png")
alien = PhotoImage(file="alien.png")
rocketImg = PhotoImage(file="rocket.png")

# Run the Tkinter event loop
window.mainloop()
