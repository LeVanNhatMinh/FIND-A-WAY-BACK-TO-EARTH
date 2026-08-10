import pygame
import math
from settings import *

class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, target_x, target_y, speed=5):
        super().__init__()
        self.image = pygame.Surface((15, 15))
        self.image.fill(PROJECTILE_COLOR)
        self.rect = self.image.get_rect(center=(x, y))
        
        # Calculate angle to target
        dx = target_x - x
        dy = target_y - y
        distance = math.hypot(dx, dy)
        
        if distance == 0:
            self.vel_x = 0
            self.vel_y = speed
        else:
            self.vel_x = (dx / distance) * speed
            self.vel_y = (dy / distance) * speed
            
    def update(self, shift):
        self.rect.x += self.vel_x + shift
        self.rect.y += self.vel_y
        
        # Kill if off screen
        if self.rect.right < 0 or self.rect.left > WIDTH or self.rect.bottom < 0 or self.rect.top > HEIGHT:
            self.kill()

class Boss(pygame.sprite.Sprite):
    def __init__(self, x, y, player_group, projectile_group):
        super().__init__()
        try:
            img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\download (1).png").convert_alpha()
            self.image = pygame.transform.scale(img, (80, 80))
        except Exception as e:
            print("Could not load boss image:", e)
            self.image = pygame.Surface((80, 80))
            self.image.fill(BOSS_COLOR)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.player_group = player_group
        self.projectile_group = projectile_group
        
        self.attack_timer = 0
        self.attack_cooldown = 90 # frames

    def attack(self):
        if self.player_group:
            player = self.player_group.sprite
            proj = Projectile(self.rect.centerx, self.rect.centery, player.rect.centerx, player.rect.centery, 6)
            self.projectile_group.add(proj)

    def update(self, shift):
        self.rect.x += shift
        
        self.attack_timer += 1
        if self.attack_timer >= self.attack_cooldown:
            self.attack()
            self.attack_timer = 0

class SuperBoss(Boss):
    def __init__(self, x, y, player_group, projectile_group):
        super().__init__(x, y, player_group, projectile_group)
        try:
            img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\download (1).png").convert_alpha()
            self.image = pygame.transform.scale(img, (95, 95))
        except Exception as e:
            self.image.fill(SUPER_BOSS_COLOR)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.attack_cooldown = 45 # Shoots twice as fast
        self.phase_timer = 0
        
    def attack(self):
        if self.player_group:
            player = self.player_group.sprite
            
            # Spread attack
            for offset_y in [-100, 0, 100]:
                proj = Projectile(self.rect.centerx, self.rect.centery, player.rect.centerx, player.rect.centery + offset_y, 8)
                self.projectile_group.add(proj)
                
    def update(self, shift):
        super().update(shift)
        
        # Hover up and down
        self.phase_timer += 0.05
        self.rect.y += math.sin(self.phase_timer) * 2

class MegaBoss(Boss):
    def __init__(self, x, y, player_group, projectile_group):
        super().__init__(x, y, player_group, projectile_group)
        try:
            img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\download (1).png").convert_alpha()
            self.image = pygame.transform.scale(img, (115, 115))
        except Exception as e:
            self.image = pygame.Surface((115, 115))
            self.image.fill((255, 0, 128))
            pygame.draw.rect(self.image, (0, 255, 255), (10, 25, 70, 15))
            pygame.draw.rect(self.image, (255, 255, 255), (35, 28, 20, 9))
        self.rect = self.image.get_rect(topleft=(x, y))
        self.attack_cooldown = 30 # Shoots every 0.5s
        self.phase_timer = 0
        
    def attack(self):
        if self.player_group:
            player = self.player_group.sprite
            # 5-bullet fan spread barrage
            for offset_y in [-140, -70, 0, 70, 140]:
                proj = Projectile(self.rect.centerx, self.rect.centery, player.rect.centerx, player.rect.centery + offset_y, 9)
                self.projectile_group.add(proj)
                
    def update(self, shift):
        super().update(shift)
        
        # Fast hover sine wave
        self.phase_timer += 0.08
        self.rect.y += math.sin(self.phase_timer) * 3.5
