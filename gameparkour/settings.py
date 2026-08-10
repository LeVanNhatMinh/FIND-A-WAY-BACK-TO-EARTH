# settings.py
# Game setup
WIDTH = 1200
HEIGHT = 700
FPS = 60
TILE_SIZE = 50

# Colors
BG_COLOR = (30, 30, 40)
PLAYER_COLOR = (0, 255, 128)
PLATFORM_COLOR = (100, 100, 200)
SPIKE_COLOR = (255, 50, 50)
BOUNCE_COLOR = (255, 200, 0)
GOAL_COLOR = (100, 255, 100)
BOSS_COLOR = (200, 0, 200)
SUPER_BOSS_COLOR = (255, 0, 0)
PROJECTILE_COLOR = (255, 255, 0)
TEXT_COLOR = (255, 255, 255)

# Physics
GRAVITY = 0.8
MAX_FALL_SPEED = 15

# Player settings
PLAYER_SPEED = 8
JUMP_POWER = -15
DOUBLE_JUMP_POWER = -12
MAX_JUMPS = 2
DASH_SPEED = 20
DASH_DURATION = 10  # frames
DASH_COOLDOWN = 60  # frames

# Legend for level maps
# ' ' = Empty
# 'X' = Platform
# 'S' = Spike (fatal)
# 'B' = Bounce pad
# 'G' = Goal (next level)
