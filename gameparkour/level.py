import pygame
from settings import *
from player import Player
from boss import Boss, SuperBoss, MegaBoss

class Chaser(pygame.sprite.Sprite):
    def __init__(self, speed):
        super().__init__()
        self.image = pygame.Surface((35, HEIGHT))
        self.image.fill((255, 30, 30)) # Bright red laser wall
        # Draw some decorative energy lines on the chaser wall
        pygame.draw.line(self.image, (255, 255, 255), (5, 0), (5, HEIGHT), 3)
        pygame.draw.line(self.image, (255, 200, 0), (25, 0), (25, HEIGHT), 2)
        self.rect = self.image.get_rect(topleft=(-250, 0))
        self.speed = speed

    def update(self, shift):
        self.rect.x += self.speed + shift

class Tile(pygame.sprite.Sprite):
    def __init__(self, pos, size, tile_type):
        super().__init__()
        self.image = pygame.Surface((size, size))
        self.tile_type = tile_type
        
        if tile_type == 'X':
            self.image.fill(PLATFORM_COLOR)
        elif tile_type == 'S':
            self.image.fill(SPIKE_COLOR)
            # Make spike slightly smaller
            self.image = pygame.Surface((size, size//2))
            self.image.fill(SPIKE_COLOR)
            pos = (pos[0], pos[1] + size//2)
        elif tile_type == 'B':
            self.image.fill(BOUNCE_COLOR)
            self.image = pygame.Surface((size, size//4))
            self.image.fill(BOUNCE_COLOR)
            pos = (pos[0], pos[1] + size - size//4)
        elif tile_type == 'G':
            try:
                img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\Screenshot 2026-08-05 222614.png").convert_alpha()
                # Make the goal twice as large (width and height)
                self.image = pygame.transform.scale(img, (size * 2, size * 2))
                # Adjust position so the bottom edge stays the same, and it's centered horizontally
                pos = (pos[0] - size // 2, pos[1] - size)
            except Exception as e:
                print("Could not load goal image:", e)
                self.image.fill(GOAL_COLOR)
            
        self.rect = self.image.get_rect(topleft=pos)
        
    def update(self, shift):
        self.rect.x += shift

class Level:
    def __init__(self, level_data, surface, switch_level_callback, perks=None, chaser_speed=0, time_limit=0):
        self.display_surface = surface
        self.level_data = level_data
        self.world_shift = 0
        self.switch_level_callback = switch_level_callback
        self.perks = perks or {}
        
        self.chaser_speed = chaser_speed
        self.time_limit = time_limit
        self.start_time = pygame.time.get_ticks()
        self.time_remaining = time_limit
        
        self.setup_level(level_data)
        
        self.chaser_group = pygame.sprite.GroupSingle()
        if chaser_speed > 0:
            self.chaser = Chaser(chaser_speed)
            self.chaser_group.add(self.chaser)
        else:
            self.chaser = None
        
        self.is_dead = False
        self.death_reason = None
        self.is_completed = False

    def setup_level(self, layout):
        self.platforms = pygame.sprite.Group()
        self.hazards = pygame.sprite.Group()
        self.goals = pygame.sprite.Group()
        self.bounces = pygame.sprite.Group()
        self.player_group = pygame.sprite.GroupSingle()
        self.boss_group = pygame.sprite.Group()
        self.projectiles = pygame.sprite.Group()
        
        for row_index, row in enumerate(layout):
            for col_index, cell in enumerate(row):
                x = col_index * TILE_SIZE
                y = row_index * TILE_SIZE
                
                if cell == 'X':
                    tile = Tile((x, y), TILE_SIZE, 'X')
                    self.platforms.add(tile)
                elif cell == 'S':
                    tile = Tile((x, y), TILE_SIZE, 'S')
                    self.hazards.add(tile)
                elif cell == 'B':
                    tile = Tile((x, y), TILE_SIZE, 'B')
                    self.bounces.add(tile)
                elif cell == 'G':
                    tile = Tile((x, y), TILE_SIZE, 'G')
                    self.goals.add(tile)
                elif cell == 'P':
                    max_jumps = 2 if self.perks.get('double_jump') else 1
                    can_dash = bool(self.perks.get('dash'))
                    self.player = Player(x, y, max_jumps, can_dash)
                    self.player_group.add(self.player)
                elif cell == 'O': # Boss
                    boss = Boss(x, y, self.player_group, self.projectiles)
                    self.boss_group.add(boss)
                elif cell == 'M': # Super Boss
                    boss = SuperBoss(x, y, self.player_group, self.projectiles)
                    self.boss_group.add(boss)
                elif cell == 'K': # Mega Boss (Cyber Robot)
                    boss = MegaBoss(x, y, self.player_group, self.projectiles)
                    self.boss_group.add(boss)
                    
    def scroll_x(self):
        player = self.player_group.sprite
        player_x = player.rect.centerx
        direction_x = player.vel.x

        if player_x < WIDTH / 4 and direction_x < 0:
            self.world_shift = PLAYER_SPEED if not player.is_dashing else DASH_SPEED
            player.vel.x = 0
        elif player_x > WIDTH - (WIDTH / 4) and direction_x > 0:
            self.world_shift = -PLAYER_SPEED if not player.is_dashing else -DASH_SPEED
            player.vel.x = 0
        else:
            self.world_shift = 0
            
    def horizontal_movement_collision(self):
        player = self.player_group.sprite
        player.rect.x += player.vel.x
        
        for sprite in self.platforms.sprites():
            if sprite.rect.colliderect(player.rect):
                if player.vel.x < 0:
                    player.rect.left = sprite.rect.right
                elif player.vel.x > 0:
                    player.rect.right = sprite.rect.left
                    
    def vertical_movement_collision(self):
        player = self.player_group.sprite
        player.rect.y += player.vel.y
        
        player.on_ground = False
        for sprite in self.platforms.sprites():
            if sprite.rect.colliderect(player.rect):
                if player.vel.y > 0:
                    player.rect.bottom = sprite.rect.top
                    player.vel.y = 0
                    player.on_ground = True
                    player.jumps_left = player.max_jumps
                elif player.vel.y < 0:
                    player.rect.top = sprite.rect.bottom
                    player.vel.y = 0
                    
    def check_hazards(self):
        player = self.player_group.sprite
        # Spikes
        for sprite in self.hazards.sprites():
            if sprite.rect.colliderect(player.rect):
                self.is_dead = True
                self.death_reason = 'hazard'
                
        # Projectiles
        for sprite in self.projectiles.sprites():
            if sprite.rect.colliderect(player.rect):
                self.is_dead = True
                self.death_reason = 'hazard'

        # Chaser wall collision
        if self.chaser and self.chaser.rect.colliderect(player.rect):
            self.is_dead = True
            self.death_reason = 'hazard'
                
        # Falling off map
        if player.rect.top > HEIGHT:
            self.is_dead = True
            self.death_reason = 'fall'
            
    def check_bounces(self):
        player = self.player_group.sprite
        for sprite in self.bounces.sprites():
            if sprite.rect.colliderect(player.rect) and player.vel.y > 0:
                player.vel.y = -22 # Super jump
                player.jumps_left = player.max_jumps
                
    def check_goal(self):
        player = self.player_group.sprite
        for sprite in self.goals.sprites():
            if sprite.rect.colliderect(player.rect):
                self.is_completed = True
                player.vel.x = 0
                player.vel.y = 0
                player.is_dashing = False
                
    def run(self):
        # Update tiles and scroll
        self.platforms.update(self.world_shift)
        self.hazards.update(self.world_shift)
        self.goals.update(self.world_shift)
        self.bounces.update(self.world_shift)
        
        # Draw tiles
        self.platforms.draw(self.display_surface)
        self.hazards.draw(self.display_surface)
        self.goals.draw(self.display_surface)
        self.bounces.draw(self.display_surface)
        
        if self.boss_group:
            self.boss_group.update(self.world_shift)
            self.boss_group.draw(self.display_surface)
            self.projectiles.update(self.world_shift)
            self.projectiles.draw(self.display_surface)

        if self.chaser_group:
            self.chaser_group.update(self.world_shift)
            self.chaser_group.draw(self.display_surface)
        
        # Player
        if not self.is_dead and not self.is_completed:
            self.player_group.update()
            self.scroll_x()
            self.horizontal_movement_collision()
            self.vertical_movement_collision()
            self.check_hazards()
            self.check_bounces()
            self.check_goal()

            # Timer check
            if self.time_limit > 0:
                elapsed = (pygame.time.get_ticks() - self.start_time) / 1000.0
                self.time_remaining = max(0.0, self.time_limit - elapsed)
                if self.time_remaining <= 0:
                    self.is_dead = True
                    self.death_reason = 'hazard'
        
        if not self.is_completed:
            self.player_group.draw(self.display_surface)
