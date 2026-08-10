import pygame
import sys
import random
from settings import *
from level import Level

# Level maps
levels = [
    # Level 1: Introduction
    [
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '             XXX            ',
        ' P    XXX               G   ',
        'XXXXXXXXXXXXXXXXXXXXXXXXXXXX'
    ],
    # Level 2: Spikes
    [
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '                            ',
        '       XXX                  ',
        ' P               SS     G   ',
        'XXXXXXXXXXXXXXXXXXXXXXXXXXXX'
    ],
    # Level 3: Long gaps
    [
        '                                ',
        '                                ',
        '                                ',
        '                                ',
        '                                ',
        '                                ',
        '                                ',
        '                                ',
        '                   XXX          ',
        '                                ',
        '        XX                      ',
        ' P                      G       ',
        'XXXXXXX     XXXX       XXX      '
    ],
    # Level 4: Bounce pads
    [
        '                                ',
        '                                ',
        '                                ',
        '                         G      ',
        '                        XXX     ',
        '                                ',
        '             XXX                ',
        '                                ',
        '                                ',
        '        XX                      ',
        '                 B              ',
        ' P               XX             ',
        'XXXXXXX                         '
    ],
    # Level 5: Parkour mix
    [
        '                                      ',
        '                                      ',
        '                                G     ',
        '                               XXX    ',
        '                                      ',
        '                      XXX             ',
        '                                      ',
        '             XX                       ',
        '                                      ',
        '        XXX                           ',
        '                 S S S S B            ',
        ' P               XXXXXXXXX            ',
        'XXXXXXX                               '
    ],
    # Level 6: The Gauntlet
    [
        '                                              ',
        '                                              ',
        '                                         G    ',
        '                                       XXXX   ',
        '                                              ',
        '                             XXX              ',
        '                   B                          ',
        '                 XXXX                         ',
        '                                              ',
        '          B                                   ',
        '        XXXX            S S                   ',
        ' P                      XXXX                  ',
        'XXXXXXX                                       '
    ],
    # Level 7: Boss
    [
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                 O            ',
        '        XX               XX                   ',
        '                 XX                      G    ',
        ' P                                      XXX   ',
        'XXXXXXX                         XXXXXXX       '
    ],
    # Level 8: Super Boss
    [
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                 M            ',
        '        XX               XX                   ',
        '                 XX                  S S G    ',
        ' P                                  XXXXXXX   ',
        'XXXXXXX SSSSSSSSSSSSSSSSSSSSSSS XXXXXXX       '
    ],
    # Level 9: Precision Spikes
    [
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '                                              ',
        '        XX               XX          G        ',
        '                S               XX  XXX       ',
        '             XXXXXX                           ',
        '        XX               S S                  ',
        ' P                       XXXX                 ',
        'XXXXXXX                                       ',
        'SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS'
    ],
    # Level 10: Chaser Rush 1
    [
        '                                                                  ',
        '                                                                  ',
        '                                                                  ',
        '                                                                  ',
        '                                                                  ',
        '                                                               G  ',
        '                                                             XXXX ',
        '                                                    XXX           ',
        '                                         XXX                      ',
        '                                XXX                               ',
        '                       XXX                                        ',
        ' P            XXX                                                 ',
        'XXXXXXXXX  XXXXXXX  XXXXXXXXX  XXXXXXX  XXXXXXXXX  XXXXXXXXXXXXXXX'
    ],
    # Level 11: Speedrun Time Trial
    [
        '                                                                ',
        '                                                                ',
        '                                                                ',
        '                                                             G  ',
        '                                                           XXXX ',
        '                                                XXX             ',
        '                                       B                        ',
        '                                     XXXX                       ',
        '                            B                                   ',
        '                          XXXX                                  ',
        '                 B                                              ',
        ' P             XXXX                                             ',
        'XXXXXXX                                                         '
    ],
    # Level 12: Dual Boss Arena
    [
        '                                                              ',
        '                                                              ',
        '                                                              ',
        '                                                              ',
        '                                                              ',
        '                                                              ',
        '                                 O             O              ',
        '        XX               XX                                   ',
        '                 XX                      XX              G    ',
        ' P                                                      XXX   ',
        'XXXXXXX                         XXXXXXX       XXXXXXXXXX      '
    ],
    # Level 13: Sky Bouncer
    [
        '                                                                          ',
        '                                                                       G  ',
        '                                                                     XXXX ',
        '                                                            B             ',
        '                                                          XXXX            ',
        '                                                 B                        ',
        '                                               XXXX                       ',
        '                                      B                                   ',
        '                                    XXXX                                  ',
        '                           B                                              ',
        '                         XXXX                                             ',
        ' P              B                                                         ',
        'XXXXXXX       XXXX                                                        '
    ],
    # Level 14: Chaser Rush 2
    [
        '                                                                                ',
        '                                                                                ',
        '                                                                             G  ',
        '                                                                          XXXXX ',
        '                                                                                ',
        '                                                      B        XXXXX            ',
        '                                                   XXXXXX                       ',
        '                                                                                ',
        '                                         XXXXXX                                 ',
        '                                B                                               ',
        '                             XXXXXX                                             ',
        ' P                                                                              ',
        'XXXXXXXXX          XXXXXX                                                       '
    ],
    # Level 15: Bullet Hell Arena
    [
        '                                                              ',
        '                                                              ',
        '                                                              ',
        '                                                              ',
        '                                                              ',
        '                                                              ',
        '                                 M             M              ',
        '        XX               XX                                   ',
        '                 XX                      XX              G    ',
        ' P                                                      XXX   ',
        'XXXXXXX                         XXXXXXX       XXXXXXXXXX      '
    ],
    # Level 16: Extreme Time Trial
    [
        '                                                                      ',
        '                                                                      ',
        '                                                                   G  ',
        '                                                                 XXXX ',
        '                                                        S S           ',
        '                                                      XXXXX           ',
        '                                             B                        ',
        '                                           XXXX                       ',
        '                                  S S                                 ',
        '                                XXXXX                                 ',
        '                       B                                              ',
        ' P                   XXXX                                             ',
        'XXXXXXX                                                               '
    ],
    # Level 17: Marathon Gauntlet
    [
        '                                                                                                  ',
        '                                                                                                  ',
        '                                                                                               G  ',
        '                                                                                             XXXX ',
        '                                                                                    S S           ',
        '                                                                          B       XXXXX           ',
        '                                                                        XXXX                      ',
        '                                                               S S                                ',
        '                                                             XXXXX                                ',
        '                                                    B                                             ',
        '                                                  XXXX                                            ',
        ' P                                       S S                                                      ',
        'XXXXXXXX  XXXXXX  XXXXXXXX  XXXXXX     XXXXX                                                      '
    ],
    # Level 18: Mega Cyber Fortress
    [
        '                                                              ',
        '                                                              ',
        '                                                              ',
        '                                                              ',
        '                                 K                            ',
        '                        XX               XX                   ',
        '                 XX                              XX      G    ',
        ' P                                                      XXX   ',
        'XXXXXXX SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSXXXXXXX      '
    ],
    # Level 19: Hell Chase
    [
        '                                                                                          ',
        '                                                                                          ',
        '                                                                                       G  ',
        '                                                                                     XXXX ',
        '                                                                          B               ',
        '                                                                        XXXX              ',
        '                                                               B                          ',
        '                                                             XXXX                         ',
        '                                                    B                                     ',
        '                                                  XXXX                                    ',
        '                                         B                                                ',
        ' P                              B      XXXX                                               ',
        'XXXXXXX  SSSSSSS  XXXXXXX     XXXX                                                        '
    ],
    # Level 20: Final Showdown
    [
        '                                                                                                        ',
        '                                                                                                        ',
        '                                                                                                     G  ',
        '                                                                                                   XXXX ',
        '                                                                                          K             ',
        '                                                                                 XX               XX    ',
        '                                                                        B                               ',
        '                                                                      XXXX                              ',
        '                                                             K                                          ',
        '                                                    XX               XX                                 ',
        '                                           B                                                            ',
        ' P                                       XXXX                                                           ',
        'XXXXXXX SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS      SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS  XXXXXXXXX               '
    ]
]

# Configs for levels (chaser speed and time limits)
level_configs = [
    # Level 1-9 (standard)
    {}, {}, {}, {}, {}, {}, {}, {}, {},
    # Level 10: Chaser Rush 1
    {'chaser_speed': 3.5},
    # Level 11: Speedrun Time Trial
    {'time_limit': 20},
    # Level 12: Dual Boss Arena
    {},
    # Level 13: Sky Bouncer
    {},
    # Level 14: Chaser Rush 2
    {'chaser_speed': 2.8},
    # Level 15: Bullet Hell Arena
    {},
    # Level 16: Extreme Time Trial
    {'time_limit': 15},
    # Level 17: Marathon Gauntlet
    {'chaser_speed': 3.8},
    # Level 18: Boss Fortress
    {},
    # Level 19: Hell Chase
    {'chaser_speed': 4.8},
    # Level 20: Final Showdown
    {'chaser_speed': 4.0, 'time_limit': 25}
]

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption('Parkour Demo')
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 32, bold=True)
        self.large_font = pygame.font.SysFont('Arial', 64, bold=True)
        
        self.current_level = 0
        self.selected_start_level = 0
        self.world2_unlocked = False
        self.lives = 3
        self.perks = {}
        self.shield = False
        self.shield_end_time = 0
        self.perk_choices = []
        self.state = 'MENU' # MENU, INTRO, PLAYING, LEVEL_COMPLETE, PERK_SELECTION, GAME_OVER, VICTORY
        self.level = None
        
        try:
            bg_img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\parkour1.png").convert()
            # Scale exactly to screen width and height to be balanced
            self.bg_image = pygame.transform.smoothscale(bg_img, (WIDTH, HEIGHT))
        except Exception as e:
            print("Could not load background image:", e)
            self.bg_image = None
            
        try:
            intro_img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\_BDzEzdiMJKSEQBZKvMuoZss6VMU01I9yULU-1uuIYIeURWoGgpqtlSHNl_k09cfemOxdzpI6_BvR_fjm6j90AlyW_XKdQ93e0gHb6CfWxbSDWGPeA6WKnfoWjT_FF0m4Ur47dEFGV-U_hCyCmFELzVJ8WcM9ROOarCkMywqPiZ1KJnY918DJPiAdHL5R.jpg").convert()
            img_w, img_h = intro_img.get_size()
            
            # Calculate scale to cover the screen without stretching
            scale = max(WIDTH / img_w, HEIGHT / img_h)
            new_w = int(img_w * scale)
            new_h = int(img_h * scale)
            
            scaled_intro = pygame.transform.smoothscale(intro_img, (new_w, new_h))
            
            # Create the final surface and center the image on it
            self.intro_image = pygame.Surface((WIDTH, HEIGHT))
            x_offset = (WIDTH - new_w) // 2
            y_offset = (HEIGHT - new_h) // 2
            self.intro_image.blit(scaled_intro, (x_offset, y_offset))
        except Exception as e:
            print("Could not load intro image:", e)
            self.intro_image = None
            
        try:
            game_bg_img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\dV4UhH.png").convert()
            img_w, img_h = game_bg_img.get_size()
            
            # Calculate scale to cover the screen without stretching
            scale = max(WIDTH / img_w, HEIGHT / img_h)
            new_w = int(img_w * scale)
            new_h = int(img_h * scale)
            
            scaled_bg = pygame.transform.smoothscale(game_bg_img, (new_w, new_h))
            
            # Create the final surface and center the image on it
            self.game_bg_image = pygame.Surface((WIDTH, HEIGHT))
            x_offset = (WIDTH - new_w) // 2
            y_offset = (HEIGHT - new_h) // 2
            self.game_bg_image.blit(scaled_bg, (x_offset, y_offset))
        except Exception as e:
            print("Could not load game background image:", e)
            self.game_bg_image = None
            
        try:
            victory_img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\c5f90724-087e-4788-a0a2-97fe95e1eff1.png").convert_alpha()
            img_w, img_h = victory_img.get_size()
            
            # Scale to cover the entire screen proportionally
            scale = max(WIDTH / img_w, HEIGHT / img_h)
            new_w = int(img_w * scale)
            new_h = int(img_h * scale)
            
            scaled_victory = pygame.transform.smoothscale(victory_img, (new_w, new_h))
            
            # Create the final surface and center the image on it
            self.victory_image = pygame.Surface((WIDTH, HEIGHT))
            x_offset = (WIDTH - new_w) // 2
            y_offset = (HEIGHT - new_h) // 2
            self.victory_image.blit(scaled_victory, (x_offset, y_offset))
        except Exception as e:
            print("Could not load victory image:", e)
            self.victory_image = None

    def load_level(self, index):
        if index < len(levels):
            cfg = level_configs[index] if index < len(level_configs) else {}
            chaser_speed = cfg.get('chaser_speed', 0)
            time_limit = cfg.get('time_limit', 0)
            self.level = Level(levels[index], self.screen, self.level_complete, self.perks, chaser_speed, time_limit)
            self.state = 'PLAYING'
        else:
            self.state = 'VICTORY'

    def level_complete(self):
        self.state = 'LEVEL_COMPLETE'
        self.complete_timer = pygame.time.get_ticks()

    def has_perk_choices(self):
        if not self.perks.get('double_jump'):
            return True
        if not self.perks.get('dash'):
            return True
        if not self.perks.get('shield'):
            return True
        if self.lives < 4:
            return True
        return False

    def generate_perk_choices(self):
        pool = []
        if not self.perks.get('double_jump'):
            pool.append({'id': 'double_jump', 'name': 'Double Jump', 'desc': 'Jump again in mid-air'})
        if not self.perks.get('dash'):
            pool.append({'id': 'dash', 'name': 'Dash', 'desc': 'Press Shift to dash'})
        if not self.perks.get('shield'):
            pool.append({'id': 'shield', 'name': 'Shield [R]', 'desc': 'Press R for 5s invincibility'})
        if self.lives < 4:
            pool.append({'id': 'heart', 'name': '+1 Life', 'desc': 'Gain an extra life'})
        
        random.shuffle(pool)
        self.perk_choices = pool[:2]

    def apply_perk(self, perk):
        if perk['id'] == 'double_jump':
            self.perks['double_jump'] = True
        elif perk['id'] == 'dash':
            self.perks['dash'] = True
        elif perk['id'] == 'shield':
            self.perks['shield'] = True
        elif perk['id'] == 'heart':
            self.lives += 1

    def next_level(self):
        self.current_level += 1
        self.load_level(self.current_level)
        
    def draw_text(self, text, font, color, x, y):
        surface = font.render(text, True, color)
        rect = surface.get_rect(center=(x, y))
        self.screen.blit(surface, rect)

    def draw_text_left(self, text, font, color, x, y):
        surface = font.render(text, True, color)
        rect = surface.get_rect(topleft=(x, y))
        self.screen.blit(surface, rect)

    def start_mystery_level(self):
        self.state = 'MYSTERY_LEVEL'
        self.mystery_dialogue_index = 0
        self.mystery_portal_unlocked = False
        
        self.mystery_dialogues = [
            ("???", "haha người tới được đây là hay rồi"),
            ("Nhân vật", "là sao ?"),
            ("???", "ngươi chưa thoát khỏi vũ trụ đâu"),
            ("Nhân vật", "( Ông này bị gì ấy nhỉ ? Những lời ông ấy nói là sao )")
        ]
        
        try:
            p_img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\download.png").convert_alpha()
            self.mystery_player_img = pygame.transform.scale(p_img, (65, 65))
        except Exception as e:
            print("Could not load mystery player image:", e)
            self.mystery_player_img = pygame.Surface((65, 65))
            self.mystery_player_img.fill((100, 200, 255))

        try:
            npc_img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\download (1).png").convert_alpha()
            self.mystery_npc_img = pygame.transform.scale(npc_img, (90, 90))
        except Exception as e:
            print("Could not load mystery NPC image:", e)
            self.mystery_npc_img = pygame.Surface((90, 90))
            self.mystery_npc_img.fill((200, 50, 200))

        try:
            portal_img = pygame.image.load(r"c:\Users\THIEN QUOC AN\Downloads\dino-game\assets\Screenshot 2026-08-05 222614.png").convert_alpha()
            self.mystery_portal_img = pygame.transform.scale(portal_img, (90, 90))
        except Exception as e:
            print("Could not load mystery portal image:", e)
            self.mystery_portal_img = pygame.Surface((90, 90))
            self.mystery_portal_img.fill((255, 215, 0))

    def draw_perk_card(self, perk, center_x, center_y, key_num):
        card_w, card_h = 450, 300
        rect = pygame.Rect(0, 0, card_w, card_h)
        rect.center = (center_x, center_y)
        
        # Draw background and border
        pygame.draw.rect(self.screen, (30, 30, 50), rect, border_radius=20)
        pygame.draw.rect(self.screen, (200, 200, 255), rect, width=4, border_radius=20)
        
        # Draw icon
        icon_y = center_y - 60
        if perk['id'] == 'double_jump':
            pygame.draw.polygon(self.screen, (100, 255, 100), [(center_x, icon_y - 25), (center_x - 20, icon_y + 5), (center_x + 20, icon_y + 5)])
            pygame.draw.polygon(self.screen, (100, 255, 100), [(center_x, icon_y + 5), (center_x - 20, icon_y + 35), (center_x + 20, icon_y + 35)])
        elif perk['id'] == 'dash':
            pygame.draw.line(self.screen, (255, 200, 50), (center_x - 30, icon_y - 15), (center_x + 20, icon_y - 15), 6)
            pygame.draw.line(self.screen, (255, 200, 50), (center_x - 40, icon_y), (center_x + 30, icon_y), 6)
            pygame.draw.line(self.screen, (255, 200, 50), (center_x - 30, icon_y + 15), (center_x + 20, icon_y + 15), 6)
        elif perk['id'] == 'shield':
            pygame.draw.circle(self.screen, (100, 200, 255), (center_x, icon_y), 30, 6)
            pygame.draw.circle(self.screen, (100, 200, 255), (center_x, icon_y), 12)
        elif perk['id'] == 'heart':
            self.draw_text('♥', self.large_font, (255, 50, 50), center_x, icon_y)
            
        # Draw Name
        self.draw_text(f"[{key_num}] {perk['name']}", self.font, (255, 255, 255), center_x, center_y + 40)
        
        # Draw Desc
        self.draw_text(perk['desc'], self.font, (180, 180, 180), center_x, center_y + 90)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            if event.type == pygame.KEYDOWN:
                if self.state == 'MENU':
                    if event.key == pygame.K_SPACE:
                        self.state = 'INTRO'
                elif self.state == 'INTRO':
                    if self.world2_unlocked:
                        if event.key == pygame.K_LEFT:
                            self.selected_start_level = max(0, self.selected_start_level - 1)
                        elif event.key == pygame.K_RIGHT:
                            self.selected_start_level = min(len(levels) - 1, self.selected_start_level + 1)
                    if event.key == pygame.K_SPACE:
                        self.current_level = self.selected_start_level if self.world2_unlocked else 0
                        self.lives = 3
                        self.perks = {}
                        self.shield = False
                        self.load_level(self.current_level)
                elif self.state == 'PLAYING':
                    if event.key == pygame.K_SPACE or event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.level.player_group.sprite.jump()
                    elif event.key == pygame.K_r and self.perks.get('shield'):
                        self.shield_end_time = pygame.time.get_ticks() + 5000
                        self.shield = True
                    elif event.key == pygame.K_n and self.world2_unlocked: # Skip to Next Level
                        self.next_level()
                    elif event.key == pygame.K_l and self.world2_unlocked: # Quick Jump to Level 14
                        self.current_level = 13
                        self.load_level(13)
                elif self.state == 'LEVEL_COMPLETE':
                    if event.key == pygame.K_SPACE and (pygame.time.get_ticks() - getattr(self, 'complete_timer', 0) > 400):
                        self.generate_perk_choices()
                        if len(self.perk_choices) == 0:
                            self.next_level()
                        else:
                            self.state = 'PERK_SELECTION'
                            self.perk_timer = pygame.time.get_ticks()
                elif self.state == 'PERK_SELECTION':
                    if len(self.perk_choices) == 0:
                        self.next_level()
                    elif (pygame.time.get_ticks() - getattr(self, 'perk_timer', 0) > 400):
                        if event.key == pygame.K_1 and len(self.perk_choices) > 0:
                            self.apply_perk(self.perk_choices[0])
                            self.next_level()
                        elif event.key == pygame.K_2 and len(self.perk_choices) > 1:
                            self.apply_perk(self.perk_choices[1])
                            self.next_level()
                elif self.state == 'GAME_OVER':
                    if event.key == pygame.K_SPACE:
                        if self.lives > 0:
                            self.load_level(self.current_level)
                        else:
                            self.current_level = self.selected_start_level if self.world2_unlocked else 0
                            self.lives = 3
                            self.perks = {}
                            self.shield = False
                            self.load_level(self.current_level)
                elif self.state == 'VICTORY':
                    if event.key == pygame.K_SPACE:
                        self.start_mystery_level()
                elif self.state == 'MYSTERY_LEVEL':
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        if self.mystery_dialogue_index < len(self.mystery_dialogues) - 1:
                            self.mystery_dialogue_index += 1
                        elif not self.mystery_portal_unlocked:
                            self.mystery_portal_unlocked = True
                            self.world2_unlocked = True
                        else:
                            self.world2_unlocked = True
                            self.state = 'MENU'

    def run(self):
        while True:
            self.handle_events()
            
            if self.state == 'MENU' and hasattr(self, 'bg_image') and self.bg_image:
                self.screen.blit(self.bg_image, (0, 0))
            elif self.state == 'INTRO' and hasattr(self, 'intro_image') and self.intro_image:
                self.screen.blit(self.intro_image, (0, 0))
            elif self.state == 'VICTORY' and hasattr(self, 'victory_image') and self.victory_image:
                self.screen.blit(self.victory_image, (0, 0))
            else:
                if hasattr(self, 'game_bg_image') and self.game_bg_image:
                    self.screen.blit(self.game_bg_image, (0, 0))
                else:
                    self.screen.fill(BG_COLOR)
            
            if self.state == 'MENU':
                pass # Only show the background image on the main menu
            elif self.state == 'INTRO':
                self.draw_text('TÌM ĐƯỜNG VỀ TRÁI ĐẤT', self.large_font, (100, 230, 255), WIDTH // 2, 80)
                self.draw_text('Find Your Way Back to Earth', self.font, (220, 220, 220), WIDTH // 2, 145)
                
                # Level Selector UI
                if self.world2_unlocked:
                    lvl_text = f"< MÀN {self.selected_start_level + 1} / {len(levels)} >"
                    self.draw_text(lvl_text, self.font, (255, 215, 0), WIDTH // 2, HEIGHT - 110)
                    self.draw_text('(Nhấn Mũi tên TRÁI / PHẢI để chọn màn chơi)', self.font, (200, 200, 200), WIDTH // 2, HEIGHT - 70)
                else:
                    self.draw_text('🔒 Chọn màn: Khóa (Qua màn 20 & Cổng Thế Giới 2 để mở)', self.font, (255, 100, 100), WIDTH // 2, HEIGHT - 90)

                self.draw_text('Press SPACE to Start', self.font, TEXT_COLOR, WIDTH // 2, HEIGHT - 35)
            
            elif self.state == 'PLAYING':
                # Update 5s active shield timer
                now = pygame.time.get_ticks()
                if hasattr(self, 'shield_end_time') and self.shield_end_time > 0:
                    if now < self.shield_end_time:
                        self.shield = True
                    else:
                        self.shield = False
                        self.shield_end_time = 0

                self.level.run()
                
                # Check level states
                if self.level.is_completed:
                    self.level_complete()
                elif self.level.is_dead:
                    if self.shield and getattr(self.level, 'death_reason', None) == 'hazard':
                        self.shield = False
                        self.shield_end_time = 0
                        self.level.is_dead = False
                        self.level.player_group.sprite.vel.y = -15
                    else:
                        self.lives -= 1
                        self.state = 'GAME_OVER'
                    
                # HUD
                self.draw_text(f'Level {self.current_level + 1} / {len(levels)}', self.font, TEXT_COLOR, 80, 30)
                hearts = "♥" * max(0, self.lives)
                self.draw_text(hearts, self.font, (255, 50, 50), WIDTH - 100, 30)
                
                # Perks HUD on top-right
                hud_y = 65
                if self.perks.get('double_jump'):
                    self.draw_text('Double Jump', self.font, (100, 255, 100), WIDTH - 110, hud_y)
                    hud_y += 35

                if self.perks.get('dash'):
                    self.draw_text('Dash [Shift]', self.font, (255, 200, 50), WIDTH - 110, hud_y)
                    hud_y += 35

                if self.perks.get('shield'):
                    if hasattr(self, 'shield_end_time') and self.shield_end_time > 0 and now < self.shield_end_time:
                        rem = (self.shield_end_time - now) / 1000.0
                        self.draw_text(f'Shield [R]: {rem:.1f}s', self.font, (100, 200, 255), WIDTH - 110, hud_y)
                        
                        # Draw blue energy shield aura around player
                        if self.level.player_group and self.level.player_group.sprite and not self.level.is_completed:
                            player_center = self.level.player_group.sprite.rect.center
                            pygame.draw.circle(self.screen, (100, 200, 255), player_center, 40, 4)
                    else:
                        self.draw_text('Shield [R]: Ready', self.font, (100, 200, 255), WIDTH - 110, hud_y)
                    hud_y += 35

                # Timer HUD
                if hasattr(self.level, 'time_limit') and self.level.time_limit > 0:
                    timer_color = (255, 50, 50) if self.level.time_remaining <= 5 else (255, 255, 100)
                    self.draw_text(f'Time: {self.level.time_remaining:.1f}s', self.font, timer_color, WIDTH // 2, 30)

                # Chaser warning HUD
                if hasattr(self.level, 'chaser_speed') and self.level.chaser_speed > 0:
                    self.draw_text('⚠️ RUN! CHASER IS PURSUING! ⚠️', self.font, (255, 50, 50), WIDTH // 2, 65)
                
            elif self.state == 'LEVEL_COMPLETE':
                self.level.run() # Keep drawing level
                # Overlay dark fade
                overlay = pygame.Surface((WIDTH, HEIGHT))
                overlay.fill((0, 0, 0))
                overlay.set_alpha(150)
                self.screen.blit(overlay, (0, 0))
                
                self.draw_text('LEVEL COMPLETE!', self.large_font, TEXT_COLOR, WIDTH//2, HEIGHT//2 - 50)
                if self.has_perk_choices():
                    self.draw_text('Press SPACE for Perks', self.font, TEXT_COLOR, WIDTH//2, HEIGHT//2 + 50)
                else:
                    self.draw_text('Press SPACE for Next Level', self.font, TEXT_COLOR, WIDTH//2, HEIGHT//2 + 50)
                
            elif self.state == 'PERK_SELECTION':
                if len(self.perk_choices) == 0:
                    self.next_level()
                else:
                    self.level.run() # Keep drawing level
                    overlay = pygame.Surface((WIDTH, HEIGHT))
                    overlay.fill((0, 0, 50))
                    overlay.set_alpha(200)
                    self.screen.blit(overlay, (0, 0))
                    
                    self.draw_text('CHOOSE A PERK', self.large_font, GOAL_COLOR, WIDTH//2, HEIGHT//4 - 50)
                    
                    if len(self.perk_choices) > 0:
                        self.draw_perk_card(self.perk_choices[0], WIDTH//4 + 50, HEIGHT//2 + 50, 1)
                    if len(self.perk_choices) > 1:
                        self.draw_perk_card(self.perk_choices[1], 3*WIDTH//4 - 50, HEIGHT//2 + 50, 2)
                
            elif self.state == 'GAME_OVER':
                self.level.run()
                overlay = pygame.Surface((WIDTH, HEIGHT))
                overlay.fill((50, 0, 0))
                overlay.set_alpha(150)
                self.screen.blit(overlay, (0, 0))
                
                if self.lives > 0:
                    self.draw_text('YOU DIED', self.large_font, SPIKE_COLOR, WIDTH//2, HEIGHT//2 - 50)
                    self.draw_text(f'Remaining: {"♥" * self.lives}', self.font, (255, 50, 50), WIDTH//2, HEIGHT//2)
                    self.draw_text('Press SPACE to Retry', self.font, TEXT_COLOR, WIDTH//2, HEIGHT//2 + 50)
                else:
                    self.draw_text('GAME OVER', self.large_font, SPIKE_COLOR, WIDTH//2, HEIGHT//2 - 50)
                    self.draw_text('Out of Lives!', self.font, TEXT_COLOR, WIDTH//2, HEIGHT//2)
                    self.draw_text('Press SPACE to Restart Game', self.font, TEXT_COLOR, WIDTH//2, HEIGHT//2 + 50)
                
            elif self.state == 'VICTORY':
                self.draw_text('YOU WIN!', self.large_font, GOAL_COLOR, WIDTH//2, HEIGHT//4)
                if not (hasattr(self, 'victory_image') and self.victory_image):
                    self.draw_text('Thanks for playing the demo!', self.font, TEXT_COLOR, WIDTH//2, HEIGHT//2 + 20)
                
                # Draw the return text near the bottom so it doesn't block the center of the image
                self.draw_text('Press SPACE to Continue...', self.font, TEXT_COLOR, WIDTH//2, HEIGHT - 50)
            
            elif self.state == 'MYSTERY_LEVEL':
                # Background
                self.screen.fill((10, 10, 25))
                
                # Draw glowing platform floor
                pygame.draw.rect(self.screen, (30, 30, 60), (0, HEIGHT - 120, WIDTH, 120))
                pygame.draw.line(self.screen, (100, 200, 255), (0, HEIGHT - 120), (WIDTH, HEIGHT - 120), 4)

                # Header Title
                self.draw_text('MÀN BÍ ẨN: ???', self.large_font, (200, 100, 255), WIDTH // 2, 60)

                # Draw Player on Left
                player_x = 220
                player_y = HEIGHT - 185
                self.screen.blit(self.mystery_player_img, (player_x, player_y))
                self.draw_text('Nhân vật', self.font, (100, 230, 255), player_x + 32, player_y - 25)

                # Draw NPC ??? on Right
                npc_x = WIDTH - 350
                npc_y = HEIGHT - 210
                self.screen.blit(self.mystery_npc_img, (npc_x, npc_y))
                self.draw_text('???', self.font, (255, 100, 255), npc_x + 45, npc_y - 25)

                # Draw World 2 Portal if unlocked
                if self.mystery_portal_unlocked:
                    portal_x = WIDTH - 180
                    portal_y = HEIGHT - 210
                    self.screen.blit(self.mystery_portal_img, (portal_x, portal_y))
                    self.draw_text('THẾ GIỚI 2', self.font, (255, 215, 0), portal_x + 45, portal_y - 25)

                # Dialogue UI Box
                box_rect = pygame.Rect(40, HEIGHT - 110, WIDTH - 80, 95)
                pygame.draw.rect(self.screen, (20, 20, 45), box_rect, border_radius=15)
                pygame.draw.rect(self.screen, (150, 100, 255), box_rect, width=3, border_radius=15)

                speaker, text = self.mystery_dialogues[self.mystery_dialogue_index]
                speaker_color = (255, 100, 255) if speaker == "???" else (100, 230, 255)
                
                # Draw Speaker Name
                self.draw_text_left(f"{speaker}:", self.font, speaker_color, 60, HEIGHT - 100)
                # Draw Dialogue Text
                self.draw_text_left(text, self.font, (240, 240, 240), 60, HEIGHT - 65)

                # Prompt
                if not self.mystery_portal_unlocked:
                    if self.mystery_dialogue_index == len(self.mystery_dialogues) - 1:
                        self.draw_text('[Nhấn SPACE để mở Cánh Cổng]', self.font, (255, 215, 0), WIDTH - 220, HEIGHT - 30)
                    else:
                        self.draw_text('[Nhấn SPACE để tiếp tục >]', self.font, (180, 180, 180), WIDTH - 200, HEIGHT - 30)
                else:
                    self.draw_text('Cánh cổng qua Thế Giới 2 đã xuất hiện! [Nhấn SPACE để về Menu]', self.font, (255, 215, 0), WIDTH // 2, HEIGHT - 30)
            
            pygame.display.update()
            self.clock.tick(FPS)

if __name__ == '__main__':
    game = Game()
    game.run()
