from tkinter import Tk, Canvas, PhotoImage
from random import randint, random


def moveShape(Key):
    if gameRunning:
        if Key.keysym == "Left":
            canvas.move(rocket, -15, 0)
        elif Key.keysym == "Right":
            canvas.move(rocket, 15, 0)
        elif Key.keysym == "Up":
            canvas.move(rocket, 0, -15)
        elif Key.keysym == "Down":
         canvas.move(rocket, 0, 15)

def spawnObstacle():
    if gameRunning:
        createObstacle()
        window.after(levelTimer, spawnObstacle)

def createObstacle():
    startPosition = randint(0, 350)
    obstacleList = [asteroid1, asteroid2, alien]
    randObstacle = randint(0,2)
    obstacle = canvas.create_image(startPosition, 0, image=obstacleList[randObstacle], ancho="nw")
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
    x_center, y_center = canvas.coords(rocket)
    
    rocket_width = 50 
    rocket_height = 50  
    x1 = x_center - rocket_width / 2
    y1 = y_center - rocket_height / 2
    x2 = x_center + rocket_width / 2
    y2 = y_center + rocket_height / 2
    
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
    else:
        displayScore()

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


def displayScore():
    global time
    canvas.create_text(200, 350, text=f"Total Time: {time}s", fill="red", font=("Arial",30))
    canvas.itemconfig(score_text, text=f"")

window = Tk()
window.title=("Dodge Dash")

canvas = Canvas(window, width=400, height=600, bg="black")
canvas.pack()


asteroid1= PhotoImage(file="asteroid1.png")
asteroid2 = PhotoImage(file="asteroid2.png")
alien = PhotoImage(file="alien.png")
rocketImg = PhotoImage(file="rocket.png")
rocket = canvas.create_image(200, 550, image=rocketImg, anchor="center") 

time = 0
score_text = canvas.create_text(200, 250, text=f"Timer: {time}s", fill="white", font=("Arial", 20))

gameRunning = True

levelTimer =1000
level = 0
level_text = canvas.create_text(50, 20, text=f"Level: {level}", fill="white", font=("Arial", 20) )

obstacleSpeed = 10 

window.bind("<Left>", moveShape)
window.bind("<Right>", moveShape)
window.bind("<Up>", moveShape)
window.bind("<Down>", moveShape)


spawnObstacle()
checkCollision()
updateScore()
updateLevel()


window.mainloop()
