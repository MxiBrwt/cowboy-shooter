import pygame

# Screen
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768
FPS = 60
TITLE = "Dead Reckoning"

# Map
MAP_WIDTH = 2048
MAP_HEIGHT = 2048

# Colors — Wild West palette
C_SAND       = (210, 180, 130)
C_DARK_SAND  = (160, 130,  80)
C_BROWN      = (101,  67,  33)
C_DARK_BROWN = ( 60,  30,  10)
C_RED        = (180,  30,  20)
C_TAN        = (205, 170, 110)
C_BLACK      = (  0,   0,   0)
C_WHITE      = (255, 255, 255)
C_SEPIA_BG   = ( 90,  60,  30)
C_GOLD       = (212, 175,  55)
C_GREY       = (120, 110, 100)

# Player
PLAYER_SPEED      = 220        # px / s
PLAYER_MAX_HEALTH = 100
PLAYER_MAX_AMMO   = 6
PLAYER_RELOAD_TIME = 1.5       # seconds
PLAYER_BULLET_DAMAGE = 34      # 3 shots to kill Scout

# Bullet
PLAYER_BULLET_SPEED = 600
ENEMY_BULLET_SPEED  = 320

# Enemy tiers  (speed, health, damage, shoot_interval, shoot_range, score)
ENEMY_TIERS = {
    "scout":      dict(speed=160, health=50,  damage=10, shoot_interval=2.0, shoot_range=350, score=100),
    "gunslinger": dict(speed=110, health=100, damage=20, shoot_interval=1.5, shoot_range=420, score=200),
    "heavy":      dict(speed= 70, health=220, damage=30, shoot_interval=2.5, shoot_range=380, score=400),
}

# Wave
WAVE_BASE_COUNT   = 5
WAVE_COUNT_STEP   = 3
WAVE_INTERMISSION = 5.0        # seconds between waves
