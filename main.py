import pygame
import sys
import random
import os
import math
import asyncio

# Khởi tạo Pygame 
pygame.init()
pygame.mixer.init()

# Cài đặt màn hình
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dino Jump Game")
clock = pygame.time.Clock()

try:
    bg_img   = pygame.image.load('assets/background.jpg').convert()
    bg_img   = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))
    bg_night_img = pygame.image.load('assets/backgroundnight.png').convert()
    bg_night_img = pygame.transform.scale(bg_night_img, (WIDTH, HEIGHT))
    dino_img = pygame.image.load('assets/dinosaur.png').convert_alpha()
    dino_night_img = pygame.image.load('assets/dino_night.png').convert_alpha()
    dino_night_img = pygame.transform.scale(dino_night_img, dino_img.get_size())
    dino_duck_img = pygame.image.load('assets/dino_duck.png').convert_alpha()
    dino_duck_img = pygame.transform.scale(dino_duck_img, (100, 50))
    tree_img = pygame.image.load('assets/tree.png').convert_alpha()
    try:
        tree_night_img = pygame.image.load('assets/treenight.jpg').convert_alpha()
        tree_night_img = pygame.transform.scale(tree_night_img, tree_img.get_size())
        tree_night_img.set_colorkey((255, 255, 255))
    except:
        tree_night_img = tree_img
    bird_img = pygame.image.load('assets/bird.png').convert_alpha()
    bird_img = pygame.transform.scale(bird_img, (40, 30))
    bird_img.set_colorkey((255, 255, 255))
    bird_night_img = pygame.image.load('assets/birdnight.png').convert_alpha()
    bird_night_img = pygame.transform.scale(bird_night_img, (40, 30))
    bird_night_img.set_colorkey((255, 255, 255))
    mushroom_img = pygame.image.load('assets/mushroom.png').convert_alpha()
    mushroom_img = pygame.transform.scale(mushroom_img, (40, 40))

    jump_sound  = pygame.mixer.Sound('sound/te.wav')
    score_sound = pygame.mixer.Sound('sound/tick.wav')

    try:
        game_font = pygame.font.Font('04B_19.TTF', 32)
    except:
        game_font = pygame.font.SysFont('Arial', 32, bold=True)

except Exception as e:
    print("Lỗi tải tài nguyên:", e)
    sys.exit()

dino_height = dino_img.get_height()
tree_height = tree_img.get_height()

async def main():
    # Khởi tạo biến trong game
    bg_x     = 0
    bg_speed = 5

    dino_x      = 50
    dino_y_base = 360 - dino_height
    dino_y      = dino_y_base
    dino_y_vel  = 0
    gravity     = 0.6
    jump_count  = 0
    is_ducking  = False
    dino_night_y_offset = -10
    bird_night_y_offset = -10
    tree_night_y_offset = -10

    tree_x = 800
    tree_y = 360 - tree_height

    bird_x = 800 + random.randint(500, 1000)
    bird_y_options = [
        360 - 40,               
        360 - dino_height - 10, 
        360 - dino_height - 40, 
    ]
    bird_y = random.choice(bird_y_options)

    tree_passed = False
    bird_passed = False

    next_mushroom_score = 10
    mushroom_active = False
    mushroom_x = 800
    mushroom_y = 360 - 40
    has_double_jump = False

    score       = 0
    game_active = True

    # Vòng lặp game chính 
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
                if game_active:
                    is_ducking = True
                    
            if event.type == pygame.KEYUP and event.key == pygame.K_DOWN:
                is_ducking = False

            if (event.type == pygame.KEYDOWN and
                event.key in [pygame.K_SPACE, pygame.K_UP]) or \
               (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1):
                if game_active:
                    if jump_count == 0:
                        dino_y_vel = -12
                        jump_count += 1
                        jump_sound.play()
                    elif jump_count == 1 and has_double_jump:
                        dino_y_vel = -12
                        jump_count += 1
                        has_double_jump = False
                        jump_sound.play()
                else:
                    game_active = True
                    tree_x      = 800
                    bird_x      = 800 + random.randint(500, 1000)
                    bird_y      = random.choice(bird_y_options)
                    score       = 0
                    bg_speed    = 5
                    dino_y      = dino_y_base
                    jump_count  = 0
                    is_ducking  = False
                    tree_passed = False
                    bird_passed = False
                    next_mushroom_score = 10
                    mushroom_active = False
                    has_double_jump = False

        if game_active:
            bg_x -= bg_speed
            if bg_x <= -WIDTH:
                bg_x = 0
                
            if jump_count > 0:
                dino_y += dino_y_vel
                dino_y_vel += gravity
                if dino_y >= dino_y_base:
                    dino_y = dino_y_base
                    jump_count = 0
                    dino_y_vel = 0

            tree_x -= bg_speed
            
            if tree_x < dino_x and not tree_passed:
                score += 1
                score_sound.play()
                tree_passed = True
                
            if tree_x < -100:
                tree_x = 800 + random.randint(0, 300)
                tree_passed = False
                
            bird_x -= bg_speed * 1.5
            
            if bird_x < dino_x and not bird_passed:
                score += 1
                score_sound.play()
                bird_passed = True
                
            if bird_x < -100:
                bird_x = 800 + random.randint(300, 800)
                bird_y = random.choice(bird_y_options)
                bird_passed = False
                
            if int(score) >= next_mushroom_score and not mushroom_active:
                mushroom_active = True
                mushroom_x = WIDTH + random.randint(100, 500)
                next_mushroom_score += 8
                
            if mushroom_active:
                mushroom_x -= bg_speed
                if mushroom_x < -100:
                    mushroom_active = False
                
            bg_speed += 0.002
            is_night = (int(score) // 10) % 2 == 1
            if is_ducking and jump_count == 0:
                current_dino_img = dino_duck_img
                current_dino_y = dino_y_base + (dino_img.get_height() - dino_duck_img.get_height())
            else:
                current_dino_img = dino_night_img if is_night else dino_img
                current_dino_y = dino_y + (dino_night_y_offset if is_night else 0)
                
            current_bird_img = bird_night_img if is_night else bird_img
            bird_wave = math.sin(pygame.time.get_ticks() * 0.005) * 15
            current_bird_y = bird_y + bird_wave + (bird_night_y_offset if is_night else 0)
            
            current_tree_img = tree_night_img if is_night else tree_img
            current_tree_y = tree_y + (tree_night_y_offset if is_night else 0)

            dino_rect = current_dino_img.get_rect(topleft=(dino_x, current_dino_y))
            tree_rect = current_tree_img.get_rect(topleft=(tree_x, current_tree_y))
            bird_rect = current_bird_img.get_rect(topleft=(bird_x, current_bird_y))
            
            if is_ducking and jump_count == 0:
                dino_rect.height = dino_duck_img.get_height() // 2
                dino_rect.top = current_dino_y + dino_duck_img.get_height() // 2
                dino_rect.inflate_ip(-20, 0)
            else:
                dino_rect.inflate_ip(-20, -20)
                
            tree_rect.inflate_ip(-20, -20)
            bird_rect.inflate_ip(-10, -10)
            
            if dino_rect.colliderect(tree_rect) or dino_rect.colliderect(bird_rect):
                game_active = False
                
            if mushroom_active:
                mushroom_rect = mushroom_img.get_rect(topleft=(mushroom_x, mushroom_y))
                if dino_rect.colliderect(mushroom_rect):
                    has_double_jump = True
                    mushroom_active = False
                    score_sound.play()
        else:
            is_night = (int(score) // 10) % 2 == 1
            current_dino_img = dino_night_img if is_night else dino_img
            current_dino_y = dino_y + (dino_night_y_offset if is_night else 0)
            current_bird_img = bird_night_img if is_night else bird_img
            bird_wave = math.sin(pygame.time.get_ticks() * 0.005) * 15
            current_bird_y = bird_y + bird_wave + (bird_night_y_offset if is_night else 0)
            current_tree_img = tree_night_img if is_night else tree_img
            current_tree_y = tree_y + (tree_night_y_offset if is_night else 0)

        if is_night:
            current_bg = bg_night_img
            text_color = (255, 255, 255)
        else:
            current_bg = bg_img
            text_color = (50, 50, 50)

        screen.blit(current_bg,   (bg_x,         0))
        screen.blit(current_bg,   (bg_x + WIDTH, 0))

        screen.blit(current_dino_img, (dino_x, current_dino_y))
        screen.blit(current_tree_img, (tree_x, current_tree_y))
        screen.blit(current_bird_img, (bird_x, current_bird_y))
        if mushroom_active:
            screen.blit(mushroom_img, (mushroom_x, mushroom_y))

        score_surf = game_font.render(f'Score: {int(score)}', True, text_color)
        screen.blit(score_surf, (10, 10))

        if not game_active:
            go_surf = game_font.render('GAME OVER - Click de choi lai', True, (255, 0, 0))
            go_rect = go_surf.get_rect(center=(WIDTH/2, HEIGHT/2))
            screen.blit(go_surf, go_rect)

        pygame.display.update()
        clock.tick(60)
        await asyncio.sleep(0)

if __name__ == "__main__":
    asyncio.run(main())
