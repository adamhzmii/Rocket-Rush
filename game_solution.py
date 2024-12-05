from tkinter import Tk, Canvas, PhotoImage, Button, Label, Entry, Toplevel
from random import randint, random

def startGame():
    canvas.pack()
    startScreen.destroy()
    initializeGame()
    
#function to initialise the game
def initializeGame():
    global rocket, timerText, level_text, keys_pressed, time, gameRunning, gamePaused, levelTimer, level, obstacleSpeed, restart, bossScreenActive
    canvas.delete("all")

    #background image
    canvas.create_image(0, 0, image=backgroundImg, anchor="nw", tags=("background"))
    #rocket object
    rocket = canvas.create_image(200, 550, image=rocketImg, anchor="center")
    
    #initialise all game variables
    keys_pressed = set()
    time = 0
    timerText = canvas.create_text(200, 250, text=f"Timer: {time}s", fill="white", font=("Courier New", 20), tags="timer")
    gameRunning = True
    gamePaused = False
    levelTimer =1000
    level = 1
    level_text = canvas.create_text(60, 25, text=f"Level: {level}", fill="white", font=("Impact", 35) )
    obstacleSpeed = 10 
    restart=False
    bossScreenActive = False
    bindKeys()
    spawnObstacle()
    checkCollision()
    updateTimer()
    updateLevel()
    move_rocket()

#function to resume the game
def ResumeGame():
    global restart
    if gameRunning:
        restart = False
        spawnObstacle()
        checkCollision()
        updateTimer()
        updateLevel()

#function to toggle the boss screen
def toggleBossKey(event=None):
    global bossScreenActive
    bossScreenActive = not bossScreenActive
    togglePause()
    if bossScreenActive:
        # Hide the game canvas and show the boss screen
        canvas.pack_forget()
        showBossScreen()
    else:
        # Hide the boss screen and show the game canvas
        bossCanvas.pack_forget()
        canvas.pack()

#function to show the boss screen
def showBossScreen():
    #create a boss screen canvas
    global bossCanvas
    bossCanvas = Canvas(window, width=400, height=600, bg="lightblue")
    bossCanvas.pack()
    
    # random fake tasks
    bossCanvas.create_text(200, 100, text="Todays task:", fill="black", font=("Courier New", 24))
    bossCanvas.create_text(200, 200, text="Complete COMP16321 Tkinter game", fill="black", font=("Courier New", 18))
    bossCanvas.create_text(200, 250, text="Complete COMP12111 lab assignment", fill="black", font=("Courier New", 18))
    bossCanvas.create_text(200, 300, text="Do laundry", fill="black", font=("Courier New", 18))
    bossCanvas.create_text(200, 350, text="Get groceries", fill="black", font=("Courier New", 18))
    bossCanvas.create_text(200, 400, text="Go to the gym", fill="black", font=("Courier New", 18))

#fucntion to bind keys for game control
def bindKeys():
    window.bind("<b>", toggleBossKey)
    window.bind("<p>", togglePause)
    window.bind(f"<KeyPress-{key_bindings['Left']}>", lambda e: keys_pressed.add("Left"))
    window.bind(f"<KeyPress-{key_bindings['Right']}>", lambda e: keys_pressed.add("Right"))
    window.bind(f"<KeyPress-{key_bindings['Up']}>", lambda e: keys_pressed.add("Up"))
    window.bind(f"<KeyPress-{key_bindings['Down']}>", lambda e: keys_pressed.add("Down"))
    window.bind(f"<KeyRelease-{key_bindings['Left']}>", lambda e: keys_pressed.discard("Left"))
    window.bind(f"<KeyRelease-{key_bindings['Right']}>", lambda e: keys_pressed.discard("Right"))
    window.bind(f"<KeyRelease-{key_bindings['Up']}>", lambda e: keys_pressed.discard("Up"))
    window.bind(f"<KeyRelease-{key_bindings['Down']}>", lambda e: keys_pressed.discard("Down"))

#function to toggle game pause
def togglePause(event=None):
    global gamePaused, pauseText, restart
    gamePaused = not gamePaused
    if gamePaused:
        pauseText = canvas.create_text(200,300, text="Paused", fill="white", font=("Impact", 40), tags="pause")
        pauseMenu()
    else:
        canvas.delete("pause")
        canvas.delete("pause_menu")
        ResumeGame()
        
#function to restart the game
def restartFunc():
    global restart, time, level, levelTimer, obstacleSpeed
    restart = True
    time = 0
    level = 1
    levelTimer = 1000
    obstacleSpeed = 10
    togglePause()

#function to display the pause menu
def pauseMenu():
    resumeButton = Button(window, text="Resume", font=("Courier New", 15), command=togglePause)
    restartButton = Button(window, text="Restart", font=("Courier New", 15), command=restartFunc)
    exitButton = Button(window, text="Exit", font=("Courier New", 15), command=window.destroy)
    canvas.create_window(200, 350, window=resumeButton, tags="pause_menu")
    canvas.create_window(200, 400, window=restartButton, tags="pause_menu")
    canvas.create_window(200, 450, window=exitButton, tags="pause_menu")

def exitButton():
    exitButton = Button(window, text="Exit", font=("Courier New", 15), command=window.destroy)
    canvas.create_window(200, 490, window=exitButton, tags="pause_menu")

#function to move the rocket a
def move_rocket():
    if gameRunning and not gamePaused:
        x1, y1, x2, y2 = canvas.bbox(rocket)
        if "Left" in keys_pressed and x1 > 0:
                canvas.move(rocket, -5, 0)
        if "Right" in keys_pressed and x2 < 400:
                canvas.move(rocket, 5, 0)  
        if "Up" in keys_pressed and y1 > 0:
                canvas.move(rocket, 0, -5) 
        if "Down" in keys_pressed and y2 < 600:
                canvas.move(rocket, 0, 5) 
    if gameRunning:
        window.after(20, move_rocket)

#function to display the setting screen for the customizable keybinds
def showSettings():
    def saveSettings():
        key_bindings["Left"] = leftKey.get()
        key_bindings["Right"] = rightKey.get()
        key_bindings["Up"] = upKey.get()
        key_bindings["Down"] = downKey.get()
        settingsScreen.destroy() #close setting window after saving

    settingsScreen = Tk()
    settingsScreen.title("Customize Controls")
    Label(settingsScreen, text="Customize Controls", font=("Arial", 16)).pack(pady=10)

    #input fields for key binding
    Label(settingsScreen, text="Move Left:").pack()
    leftKey = Entry(settingsScreen)
    leftKey.insert(0, key_bindings["Left"])
    leftKey.pack(pady=5)

    Label(settingsScreen, text="Move Right:").pack()
    rightKey = Entry(settingsScreen)
    rightKey.insert(0, key_bindings["Right"])
    rightKey.pack(pady=5)

    Label(settingsScreen, text="Move Up:").pack()
    upKey = Entry(settingsScreen)
    upKey.insert(0, key_bindings["Up"])
    upKey.pack(pady=5)

    Label(settingsScreen, text="Move Down:").pack()
    downKey = Entry(settingsScreen)
    downKey.insert(0, key_bindings["Down"])
    downKey.pack(pady=5)

    Button(settingsScreen, text="Save", command=saveSettings).pack(pady=10)
    settingsScreen.mainloop()

def key_press(event):
    keys_pressed.add(event.keysym)

def key_release(event):
    if event.keysym in keys_pressed:
        keys_pressed.remove(event.keysym)

#funciton to spawn obstacles 
def spawnObstacle():
    if gameRunning and not gamePaused:
        createObstacle()
        window.after(levelTimer, spawnObstacle)

#function to create a new obstacle 
def createObstacle():
    startPosition = randint(0, 350)
    obstacleList = [asteroid1, asteroid2, alien]
    randObstacle = randint(0,2)
    obstacle = canvas.create_image(startPosition, 0, image=obstacleList[randObstacle], anchor="nw")
    moveObstacle(obstacle)

#function to move obstacles 
def moveObstacle(obstacle):
    if gameRunning and not gamePaused:
        canvas.move(obstacle, 0, obstacleSpeed)
        if canvas.coords(obstacle)[1] < 600:
            window.after(60, moveObstacle, obstacle)
        else:
            canvas.delete(obstacle) 
    if gamePaused:
        canvas.delete(obstacle)

#function to check for collision between rocket and obstacles
def checkCollision():
    global gameRunning
    if not gamePaused:
        x1, y1, x2, y2 = canvas.bbox(rocket)
        overlapping = canvas.find_overlapping(x1, y1, x2, y2)
        for item in overlapping:
            if item != rocket and "background" not in canvas.gettags(item) and "timer" not in canvas.gettags(item):
                canvas.create_text(200, 190, text="Game Over", fill="red", font=("Impact", 80))
                gameRunning = False
                restartButton()
                exitButton()
                return 
    if gameRunning:
        window.after(50, checkCollision)

#function to add a restart button when the game ends
def restartButton():
    restartButton = Button(window, text="Restart", font=("Courier New",20), command=initializeGame)
    canvas.create_window(200, 450, window=restartButton)

#function to update the game timer
def updateTimer():
    global time
    if gameRunning and not gamePaused:
        time += 1
        canvas.itemconfig(timerText, text=f"Timer: {time}s")
        window.after(1000, updateTimer)
    elif not gameRunning:
        displayTime()

#function to update the level based on the timer
def updateLevel():
    global level, obstacleSpeed, levelTimer, time
    if gameRunning and not gamePaused:
        if time > 10 and time <= 20:
            level = 2
            canvas.itemconfig(level_text, text=f"Level: {level}")
            obstacleSpeed = 15
            levelTimer = 750
        if time > 20 and time <= 30:
            level = 3
            canvas.itemconfig(level_text, text=f"Level: {level}")
            obstacleSpeed = 20
            levelTimer = 600
        if time > 30 and time <= 40:
            level = 4
            canvas.itemconfig(level_text, text=f"Level: {level}")
            obstacleSpeed = 25
            levelTimer = 500
        if time > 40 and time <= 50:
            level = 5
            canvas.itemconfig(level_text, text=f"Level: {level}")
            obstacleSpeed = 30
            levelTimer = 400
        if time > 50 and time <= 60:
            level = 6
            canvas.itemconfig(level_text, text=f"Level: {level}")
            obstacleSpeed = 35
            levelTimer = 350
        if time > 60 and time <= 70:
            level = 7
            canvas.itemconfig(level_text, text=f"Level: {level}")
            obstacleSpeed = 38
            levelTimer = 320
        if time > 70 and time <= 80:
            level = 8
            canvas.itemconfig(level_text, text=f"Level: {level}")
            obstacleSpeed = 40
            levelTimer = 300
        if time > 80 and time <= 90:
            level = 9
            canvas.itemconfig(level_text, text=f"Level: {level}")
            obstacleSpeed = 42
            levelTimer = 290
        if time > 90 and time <= 100:
            level = 10
            canvas.itemconfig(level_text, text=f"Level: {level}")
            obstacleSpeed = 43
            levelTimer = 285
        window.after(1000, updateLevel)

#function to display the final time and leaderboard at the end of the game
def displayTime():
    global time

    def saveAndExit():
        name = nameEntry.get().strip()  # Retrieve the entered name
        if name:  # Save only if a name is entered
            saveScore(name, time)  # Pass name and score to saveScore
            scoreWindow.destroy()  # Close the score entry window
            displayLeaderboard()  # Show the updated leaderboard

    scoreWindow = Toplevel(window)
    scoreWindow.title("Game Over")
    scoreCanvas = Canvas(scoreWindow, width=400, height=300, bg="black")
    scoreCanvas.pack()

    scoreCanvas.create_text(200, 50, text="Game Over", fill="red", font=("Impact", 40))
    scoreCanvas.create_text(200, 100, text=f"Total Time: {time}s", fill="white", font=("Courier New", 20))
    scoreCanvas.create_text(200, 150, text="Enter Your Name:", fill="white", font=("Courier New", 18))

    nameEntry = Entry(scoreWindow, font=("Courier New", 18))
    scoreCanvas.create_window(200, 180, window=nameEntry)

    saveButton = Button(scoreWindow, text="Save", font=("Courier New", 15), command=saveAndExit)
    scoreCanvas.create_window(200, 230, window=saveButton)

#function to save a player's score
def saveScore(name, score):
    with open("leaderboard.txt", "a") as file:
        file.write(f"{name},{score}\n")

#function to get the leaderboard from the leaderboard.txt file
def getLeaderboard():
    try:
        with open("leaderboard.txt", "r") as file:
            scores = []
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 2: 
                    name, score = parts
                    scores.append((name, int(score)))
            scores.sort(key=lambda x: x[1], reverse=True)  
            return scores[:5] 
    except FileNotFoundError:
        return []

#function to display the leaderboard
def displayLeaderboard():
    leaderboard = getLeaderboard()
    leaderboardWindow = Toplevel(window)
    leaderboardWindow.title("Leaderboard")
    leaderboardCanvas = Canvas(leaderboardWindow, width=400, height=400, bg="black")
    leaderboardCanvas.pack()

    leaderboardCanvas.create_text(200, 50, text="Leaderboard", fill="white", font=("Courier New", 24))

    y_position = 100
    if not leaderboard:
        leaderboardCanvas.create_text(200, y_position, text="No scores yet!", fill="white", font=("Courier New", 18))
    else:
        for idx, (name, score) in enumerate(leaderboard):
            leaderboardCanvas.create_text(200, y_position, text=f"{idx + 1}. {name} - {score}s", fill="white", font=("Courier New", 18))
            y_position += 30
    
window = Tk()
window.title("Rocket Rush")

#Default key bindings
key_bindings = {"Left": "a", "Right": "d", "Up": "w", "Down": "s"}

#main game canvas
canvas = Canvas(window, width=400, height=600, bg="black")
backgroundImg = PhotoImage(file="spaceBackground.png")  
canvas.create_image(0, 0, image=backgroundImg, anchor="nw", tags=("background",))

#start screen canvas
startScreen = Canvas(window, width=400, height=600, bg="black")
startScreen.create_image(0, 0, image=backgroundImg, anchor="nw", tags=("background",))
startScreen.create_text(200, 250, text="Rocket Rush", fill="white", font=("Impact", 40))
startScreen.pack()

startButton = Button(window, text="Start", font=("Impact",20), command=startGame)
startScreen.create_window(200, 350, window=startButton)

settingsButton = Button(window, text="Settings", font=("Impact", 20), command=showSettings)
startScreen.create_window(200, 400, window=settingsButton)

leaderboardButton = Button(window, text="Leaderboard", font=("Impact", 20), command=displayLeaderboard)
startScreen.create_window(200, 450, window=leaderboardButton)

#images
asteroid1= PhotoImage(file="asteroid1.png")
asteroid2 = PhotoImage(file="asteroid2.png")
alien = PhotoImage(file="alien.png")
rocketImg = PhotoImage(file="rocket.png")


window.mainloop()
