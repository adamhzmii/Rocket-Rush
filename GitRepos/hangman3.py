import random

theWords = []
file = open("dictionary.txt", "r")
for line in file:
    line = line.rstrip()
    theWords.append(line)
    word = random.choice(theWords)
numberOfChars = len(word)
count = 0
win = False
guesses = ""
answer=""
for i in range (numberOfChars) :
    answer += "_"
while count < 10 and not win :
    count += 1
    guess = input("Enter guess " + str(count) +"/10:")
    guesses = guesses + guess
    tmp = ""
    i = 0
    while i < len(word) :
        if word[i] == guess : 
            tmp = tmp + guess
        else :
            tmp = tmp + answer[i]
        i = i + 1
    if answer != tmp :
        print ("good guess")
        count = count - 1
        answer = tmp 
    else :
        print ("not a good guess LOL")
    if answer == word :
        print ("Well done you win!")
        win = True 
    print (str(10 - count) + ("/10 guess left."))
    print ("your guesses:" + guesses)
    print ("The word so far: " + answer)

