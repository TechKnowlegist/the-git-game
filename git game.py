# type: ignore
import pgzrun
import random

# 1. Window Setup
WIDTH = 600
HEIGHT = 600

# 2. Player and Goal
player = Rect((300, 300), (50, 50))
goal = Rect((100, 100), (30, 30))
score = 0

def draw():
    screen.clear()
    screen.draw.filled_rect(player, "green")
    screen.draw.filled_rect(goal, "yellow")
    screen.draw.text(f"Score: {score}", (20, 20), fontsize=40)

def update():
    global score
    
    # Movement
    if keyboard.left: player.x -= 5
    if keyboard.right: player.x += 5
    if keyboard.up: player.y -= 5
    if keyboard.down: player.y += 5

    # Sound and Collision
    if player.colliderect(goal):
        # This only works if the sounds folder is in the 'learning' folder!
        sounds.yay.play() 
        
        goal.x = random.randint(50, 550)
        goal.y = random.randint(50, 550)
        score += 1

pgzrun.go()