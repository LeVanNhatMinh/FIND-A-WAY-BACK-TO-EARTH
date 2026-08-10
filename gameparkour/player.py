import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, max_jumps=1, can_dash=False):
        super().__init__()
        try:
            img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\download.png").convert_alpha()
            self.original_image = pygame.transform.scale(img, (55, 55))
        except Exception as e:
            print("Could not load image:", e)
            self.original_image = pygame.Surface((55, 55))
            self.original_image.fill(PLAYER_COLOR)
            
        self.image = self.original_image
        self.rect = self.image.get_rect(topleft=(x, y))
        
        # Movement
        self.vel = pygame.math.Vector2(0, 0)
        self.max_jumps = max_jumps
        self.can_dash = can_dash
        self.jumps_left = self.max_jumps
        self.on_ground = False
        
        # Dash mechanics
        self.dash_cooldown_timer = 0
        self.dash_timer = 0
        self.facing_right = True
        self.is_dashing = False

    def handle_input(self):
        keys = pygame.key.get_pressed()
        
        if not self.is_dashing:
            # Horizontal movement
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                self.vel.x = -PLAYER_SPEED
                self.facing_right = False
            elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                self.vel.x = PLAYER_SPEED
                self.facing_right = True
            else:
                self.vel.x = 0
                
            # Dash
            if self.can_dash and (keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]) and self.dash_cooldown_timer == 0:
                self.is_dashing = True
                self.dash_timer = DASH_DURATION
                self.dash_cooldown_timer = DASH_COOLDOWN
                if self.facing_right:
                    self.vel.x = DASH_SPEED
                else:
                    self.vel.x = -DASH_SPEED
                self.vel.y = 0 # stop vertical movement while dashing

    def jump(self):
        if self.jumps_left > 0 and not self.is_dashing:
            if self.jumps_left == self.max_jumps:
                self.vel.y = JUMP_POWER
            else:
                self.vel.y = DOUBLE_JUMP_POWER
            self.jumps_left -= 1
            self.on_ground = False

    def apply_gravity(self):
        if not self.is_dashing:
            self.vel.y += GRAVITY
            if self.vel.y > MAX_FALL_SPEED:
                self.vel.y = MAX_FALL_SPEED

    def update_timers(self):
        if self.dash_cooldown_timer > 0:
            self.dash_cooldown_timer -= 1
            
        if self.dash_timer > 0:
            self.dash_timer -= 1
            if self.dash_timer == 0:
                self.is_dashing = False
                self.vel.x = 0 # Stop dash momentum

    def update(self):
        self.handle_input()
        self.apply_gravity()
        self.update_timers()
        
        # Update image facing direction
        if self.facing_right:
            self.image = self.original_image
        else:
            self.image = pygame.transform.flip(self.original_image, True, False)
