import pygame
import sys
import random
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
# Khởi tạo Pygame
pygame.init()
pygame.mixer.init()

# Cài đặt màn hình
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dino Jump Game")
clock = pygame.time.Clock()

# Tải tài nguyên (Assets)
try:
    # Hình ảnh
    bg_img = pygame.image.load('assets/background.jpg').convert()
    bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT)) # Scale cho vừa màn hình
    dino_img = pygame.image.load('assets/dinosaur.png').convert_alpha()
    tree_img = pygame.image.load('assets/tree.png').convert_alpha()
    
    bird_img = pygame.image.load('assets/bird.png').convert_alpha()
    bird_img = pygame.transform.scale(bird_img, (40, 30))
    bird_img.set_colorkey((255, 255, 255))
    mushroom_img = pygame.image.load('assets/mushroom.png').convert_alpha()
    mushroom_img = pygame.transform.scale(mushroom_img, (40, 40)) # Xoá phông trắng ảnh chim
    
    # Âm thanh
    jump_sound = pygame.mixer.Sound('sound/te.wav')
    score_sound = pygame.mixer.Sound('sound/tick.wav')
    
    # Font chữ (dự đoán đuôi file font là .ttf)
    try:
        game_font = pygame.font.Font('04B_19.TTF', 32)
    except:
        # Nếu font không load được hoặc có đuôi khác, dùng font mặc định
        game_font = pygame.font.SysFont('Arial', 32, bold=True)
        
except Exception as e:
    print("Lỗi tải tài nguyên:", e)
    print("Đảm bảo bạn đã lưu file code (dino_game.py) cùng thư mục với các thư mục 'assets', 'sound' và file '04B_19.TTF'.")
    sys.exit()

# Lấy kích thước ảnh để tính toán tọa độ dễ hơn
dino_width, dino_height = dino_img.get_size()
tree_width, tree_height = tree_img.get_size()
bird_width, bird_height = bird_img.get_size()

# Biến số trong game
bg_x = 0
bg_speed = 5

dino_x = 50
dino_y_base = 360 - dino_height # Cân chỉnh theo chiều cao nền sau khi đã scale background
dino_y = dino_y_base
dino_y_vel = 0
gravity = 0.6
jump_count = 0

tree_x = 800
tree_y = 360 - tree_height

bird_x = 800 + random.randint(500, 1000)
bird_y_options = [200, 250, 300]
bird_y = random.choice(bird_y_options)

next_mushroom_score = 10
mushroom_active = False
mushroom_x = 800
mushroom_y = 360 - 40
has_double_jump = False

score = 0
game_active = True

# Khởi tạo màn đêm
dark_surface = pygame.Surface((WIDTH, HEIGHT))
dark_surface.fill((0, 0, 0))
dark_surface.set_alpha(150)

# Vòng lặp game chính
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        # Nhấn phím SPACE, Mũi tên Lên hoặc Click chuột để nhảy/chơi lại
        if (event.type == pygame.KEYDOWN and event.key in [pygame.K_SPACE, pygame.K_UP]) or \
           (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1):
            if game_active:
                if jump_count == 0:
                    dino_y_vel = -12
                    jump_count += 1
                    jump_sound.play()
                elif jump_count == 1 and has_double_jump:
                    dino_y_vel = -12
                    jump_count += 1
                    has_double_jump = False # Xài xong mất buff
                    jump_sound.play()
            else:
                # Chơi lại
                game_active = True
                tree_x = 800
                bird_x = 800 + random.randint(500, 1000)
                bird_y = random.choice(bird_y_options)
                score = 0
                bg_speed = 5
                dino_y = dino_y_base
                jump_count = 0
                next_mushroom_score = 8
                mushroom_active = False
                has_double_jump = False

    if game_active:
        # Di chuyển nền tảng (tạo cảm giác khủng long đang chạy)
        bg_x -= bg_speed
        if bg_x <= -WIDTH:
            bg_x = 0
            
        # Logic nhảy của khủng long
        if jump_count > 0:
            dino_y_vel += gravity
            dino_y += dino_y_vel
            if dino_y >= dino_y_base:
                dino_y = dino_y_base
                jump_count = 0
                dino_y_vel = 0
            
        # Di chuyển chướng ngại vật (cây)
        tree_x -= bg_speed
        if tree_x < -tree_width:
            # Xuất hiện lại ở bên phải màn hình ngẫu nhiên
            tree_x = WIDTH + random.randint(100, 400)
            score += 1
            # Tăng điểm và tốc độ
            if score % 5 == 0:
                score_sound.play()
                bg_speed += 0.5 
                
        # Di chuyển chim bay
        bird_x -= (bg_speed + 1.5)
        if bird_x < -bird_width:
            bird_x = 800 + random.randint(500, 1000)
            bird_y = random.choice(bird_y_options)
            
        # Logic sinh nấm mỗi 8 điểm
        if int(score) >= next_mushroom_score and not mushroom_active:
            mushroom_active = True
            mushroom_x = WIDTH + random.randint(100, 500)
            next_mushroom_score += 8
            
        if mushroom_active:
            mushroom_x -= bg_speed
            if mushroom_x < -100:
                mushroom_active = False
                
        # Xử lý va chạm
        # Tạo Hitbox nhỏ hơn một chút cho cây để tránh trường hợp chạm nhẹ đã thua
        dino_rect = pygame.Rect(dino_x + 10, dino_y + 10, dino_width - 20, dino_height - 20)
        tree_rect = pygame.Rect(tree_x + 5, tree_y + 10, tree_width - 10, tree_height - 10)
        bird_rect = pygame.Rect(bird_x + 5, bird_y + 5, bird_width - 10, bird_height - 10)
        
        if dino_rect.colliderect(tree_rect) or dino_rect.colliderect(bird_rect):
            game_active = False
            
        # Kiểm tra ăn nấm
        if mushroom_active:
            mushroom_rect = mushroom_img.get_rect(topleft=(mushroom_x, mushroom_y))
            if dino_rect.colliderect(mushroom_rect):
                has_double_jump = True
                mushroom_active = False
                score_sound.play()

    # Vẽ các thành phần lên màn hình
    # Ghép 2 hình nền để di chuyển lặp lại
    screen.blit(bg_img, (bg_x, 0))
    screen.blit(bg_img, (bg_x + WIDTH, 0))
    
    screen.blit(dino_img, (dino_x, dino_y))
    screen.blit(tree_img, (tree_x, tree_y))
    screen.blit(bird_img, (bird_x, bird_y))
    if mushroom_active:
        screen.blit(mushroom_img, (mushroom_x, mushroom_y))
        
    # Hiệu ứng Ngày và Đêm (Rèm đen)
    if (int(score) // 10) % 2 == 1:
        screen.blit(dark_surface, (0, 0))
        text_color = (255, 255, 255) # Điểm số màu trắng ban đêm cho dễ nhìn
    else:
        text_color = (50, 50, 50)    # Điểm số màu đen ban ngày
    
    # Hiển thị điểm số
    score_surface = game_font.render(f'Score: {int(score)}', True, text_color)
    screen.blit(score_surface, (10, 10))
    
    # Hiển thị Game Over
    if not game_active:
        game_over_surf = game_font.render('GAME OVER - Click de choi lai', True, (255, 0, 0))
        game_over_rect = game_over_surf.get_rect(center=(WIDTH/2, HEIGHT/2))
        screen.blit(game_over_surf, game_over_rect)

    # Cập nhật màn hình và tốc độ khung hình
    pygame.display.update()
    clock.tick(60)
