from cmu_graphics import *

app.errorCount = 0
#dangleman
app.background = gradient('lightSalmon','gold', start = 'top')
Rect(0,280,400,120, fill = gradient('silver','thistle', start='bottom'))

#dangleman stand
stand = Group(
    Line(240,280,360,280, lineWidth = 4),
    Line(300,280,300,60, lineWidth = 4),
    Line(300,60,180,60, lineWidth = 4)
    )
stand.centerX = 300
stand.bottom = 320

#man
head = Circle(180,90,30, fill=None, border='black')
body = Line(180,120,180,220)
rightArm = Line(180,160,220,140)
leftArm = Line(180,160,140,140)
rightLeg = Line(180,220,220,260)
leftLeg = Line(180,220,140,260)
dangleman = Group(head, body, rightArm, leftArm, rightLeg, leftLeg)
dangleman.visible = False
dangleman.centerX = 210
dangleman.top = 95

#buttons
newGame = Group(
    Rect(40,20,140,60, fill=gradient('paleGreen','lightSeaGreen'), border='black'),
    Label('New Game', 110,50, font='caveat', size=30)
    )

guessButton = Group(
    Rect(240,20,140,60, fill=gradient('paleGreen','lightSeaGreen'), border='black'),
    Label('Guess', 310,50, font='caveat', size=30)
    )
    
newGame.visible = True
guessButton.visible = False
    
#global labels to use to bypass local variables
word = Label('',205,280, size =40)
guess = Label('',205,320, size = 40)
display = Label('',205,360, size = 40)
guessChar = Label('',205,240, size = 40)
temp = Label('',0,0)
attemptedChar = []
attCharsL = Label('Attempted Char:',100,305)
notification = Label('',85,150)

word.visible = False #word that is supposed to be guessed
guess.visible = False #guess with underscores to be replaced with letters
display.visible = True #string on screen
guessChar.visible = False #letter guessed
temp.visible = False
attCharsL.visible = False #Label where the list is saved and displayed
notification.visible = True #running notification screen to show guesses left, already guessed, etc

#final display variables
d0 = Label('',20,360, size = 40)
d1 = Label('',55,360, size = 40)
d2 = Label('',90,360, size = 40)
d3 = Label('',125,360, size = 40)
d4 = Label('',160,360, size = 40)
d5 = Label('',195,360, size = 40)
d6 = Label('',230,360, size = 40)
d7 = Label('',265,360, size = 40)
d8 = Label('',300,360, size = 40)
d9 = Label('',335,360, size = 40)
d10 = Label('',370,360, size = 40)
    
###
    
#updates display after each guess
def updateDisplay(guessP):
    display.value = ''
    
    #logic: it's called twice the first time x is underscores and the second it's a letter so it replaces correctly
    for x in guessP:
        display.value += x
        display.value += ' '
        
#draws dangleman
def displayDangleman(errs):
    if (errs == 0):
        head.visible = False
        body.visible = False
        rightArm.visible = False
        leftArm.visible = False
        rightLeg.visible = False
        leftLeg.visible = False
        dangleman.visible = False
    if (errs == 1):
        head.visible = True
    if (errs > 1):
        body.visible = True
    if (errs > 2):
        rightArm.visible = True
    if (errs > 3):
        leftArm.visible = True
    if (errs > 4):
        rightLeg.visible = True
    if (errs > 5):
        leftLeg.visible = True
    if (errs > 6):
        dangleman.visible = True
    if (dangleman.visible == True): 
        guessButton.visible = False
        notification.value = "You lose!"
        notification.size = 30
        notification.fill = 'red'
        stand.opacity = 20
        dangleman.opacity = 20
        finalDisplay()

def onMousePress(mouseX, mouseY):
    if (newGame.hits(mouseX,mouseY)==True):
        #resetting all the strings
        letters = 0
        word.value = ''
        guess.value = ''
        display.value = ''
        guessChar.value = ''
        temp.value = ''
        
        stand.opacity = 100
        dangleman.opacity = 100
        app.errorCount = 0
        displayDangleman(0)
        attemptedChar.clear()
        attCharsL.value = ''
        notification.value = ''
        notification.size = 12
        notification.fill = 'black'
        
        #resetting the final display variables
        d0.value = ''
        d1.value = ''
        d2.value = ''
        d3.value = ''
        d4.value = ''
        d5.value = ''
        d6.value = ''
        d7.value = ''
        d8.value = ''
        d9.value = ''
        d10.value = ''
        
        d0.fill = 'black'
        d1.fill = 'black'
        d2.fill = 'black'
        d3.fill = 'black'
        d4.fill = 'black'
        d5.fill = 'black'
        d6.fill = 'black'
        d7.fill = 'black'
        d8.fill = 'black'
        d9.fill = 'black'
        d10.fill = 'black'
        
        #solution input
        word.value = app.getTextInput('Input word(s) - Max 11 chars displayed:')
        word.value = word.value.upper().strip()
        word.value = word.value[:11]
        
        #using temp to only accept letters and spaces in between
        for x in word.value:
            if ((x.isalpha()) or (x == ' ')):
                temp.value += x 
        word.value = temp.value
        
        guessButton.visible = True
        
        #looping through solution and replacing the display with underscores
        guess.value = ''
        for x in word.value:
            if (x == ' '):
                guess.value += ' '
            else:
                guess.value += '_'
            
        updateDisplay(guess.value)
    
    #guess a character input
    if (guessButton.hits(mouseX,mouseY)):
        guessChar.value = app.getTextInput('Input a character to guess:')
        guessChar.value = guessChar.value.upper().strip()
        correctGuess = False
        
        #sanitizing string using temp again
        temp.value = ''
        for x in guessChar.value:
            if (x.isalpha()):
                temp.value += x
        guessChar.value = temp.value[0:1] #only takes first character
        
        #if guessChar was already attempted then inform user and skip loop
        if guessChar.value in attemptedChar:
            notification.value = 'You already guessed this letter!'
        else:
            attemptedChar.append(guessChar.value) #adding guessed character to a list that will be checked for duplicates
            notification.value = ''
            attCharsL.value = 'Attempted characters: ' + str(attemptedChar)
            attCharsL.visible = True
            attCharsL.left = 10

        
            #replacing asterisk with correct letter
            for x in range(len(word.value)):
                if (word.value[x] == guessChar.value):
                    guess.value = guess.value[:x] + guessChar.value + guess.value[x+1:]
                    correctGuess = True
                
            
            updateDisplay(guess.value)
            
            #increases errorCount
            if (correctGuess == False):
                app.errorCount += 1
                displayDangleman(app.errorCount)
            #checks to see if you win
            else:
                if (guess.value.find('_') < 0):
                    guessButton.visible = False
                    notification.value = 'You win!'
                    notification.size = 30
                    notification.fill = 'green'
                    stand.opacity = 20
                    finalDisplay()

#Shows the original word(s) and puts the missed characters in red
#By saving each letter in a separate label
def finalDisplay():
    display.value = ''
    
    for ltr in range(len(word.value)):
        if (ltr == 0):
            d0.value = word.value[ltr]
            if (word.value[ltr] != guess.value[ltr]):
                d0.fill = 'red'
        elif (ltr == 1):
            d1.value = word.value[ltr]
            if (word.value[ltr] != guess.value[ltr]):
                d1.fill = 'red'
        elif (ltr == 2):
            d2.value = word.value[ltr]
            if (word.value[ltr] != guess.value[ltr]):
                d2.fill = 'red'
        elif (ltr == 3):
            d3.value = word.value[ltr]
            if (word.value[ltr] != guess.value[ltr]):
                d3.fill = 'red'
        elif (ltr == 4):
            d4.value = word.value[ltr]
            if (word.value[ltr] != guess.value[ltr]):
                d4.fill = 'red'
        elif (ltr == 5):
            d5.value = word.value[ltr]
            if (word.value[ltr] != guess.value[ltr]):
                d5.fill = 'red'
        elif (ltr == 6):
            d6.value = word.value[ltr]
            if (word.value[ltr] != guess.value[ltr]):
                d6.fill = 'red'
        elif (ltr == 7):
            d7.value = word.value[ltr]
            if (word.value[ltr] != guess.value[ltr]):
                d7.fill = 'red'
        elif (ltr == 8):
            d8.value = word.value[ltr]
            if (word.value[ltr] != guess.value[ltr]):
                d8.fill = 'red'
        elif (ltr == 9):
            d9.value = word.value[ltr]
            if (word.value[ltr] != guess.value[ltr]):
                d9.fill = 'red'
        elif (ltr == 10):
            d10.value = word.value[ltr]
            if (word.value[ltr] != guess.value[ltr]):
                d10.fill = 'red'

app.run()