import pygame # import dependencies
import random
import winsound

# declare constants

HEIGHT = 300 # define the height of the window
WIDTH = 400 # define the width of the window
WHITE = (255, 255, 255) # define the colour white to use repeatedly
BLACK = (0,0,0) # define the colour black to use repeatedly
RADIUS = 15 # define the radius of the ball
FREQUENCY = 2500 # define the frequency of the beep
DURATION = 10 # define the duration of the beep

# declare necessary variables

X = random.randint(1, int(WIDTH / 2)) # pick up the starting x-coordinate of the ball randomly
Y = random.randint(1, int(HEIGHT / 2)) # pick up the starting y-coordinate of the ball randomly
VX = 0.02 # set variables to keep track of the x-velocity
VY = 0.02 # set variables to keep track of the y-velocity


# initialize pygame
pygame.init()

# create the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Ball")

# function to draw a circle
def drawCircle():
    # a function that draws a circle on the screen
    pygame.draw.circle(screen, WHITE, [X, Y], RADIUS, 0)

# create the game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    drawCircle() # draw the circle on the screen

    pygame.display.update() # update the screen

    screen.fill(BLACK) # fill the screen after each update

    # increment the values of X and Y
    X += VX
    Y += VY

    # decrement the values of X and Y if wall detected
    if X > WIDTH or X < 1:
        VX *= -1
        winsound.Beep(FREQUENCY, DURATION) # play the beep if wall detected
    if Y > HEIGHT or Y < 1:
        VY *= -1
        winsound.Beep(FREQUENCY, DURATION)

pygame.quit() # close the pygame after program completion