import math
import random
import pygame

SCREEN_WIDTH=800
SCREEN_HEIGHT=500
PLAYER_START_X=370
PLAYER_START_Y=380
ENEMYE_START_Y_MIN=50
ENEMYE_START_Y_MAX=150
ENEMY_SPEED_X=4
ENEMY_SPEED_Y=40
BULLET_SPEED_Y=10
COLISSION_DISTANCE=27

pygame.init()

screen=pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

background=pygame.image.load('Space image.jpg')

pygame.display.set_caption("Space Invaders")
icon=pygame.image.load('UFO.webp')
pygame.display.set_icon(icon)

playerImg=pygame.image.load('Player 1.jpg')
playerX=PLAYER_START_X
playerY=PLAYER_START_Y
playerX_change=0

enemyImg=[]
enemyX=[]
enemyY=[]
enemyX_change=[]
enemyY_change=[]
number_of_enemies=6
for i in range(number_of_enemies):
    enemyImg.append(pygame.image.load('Enemy 1.jpg'))
   