import pygame

clock = pygame.time.Clock()

pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption('Hra ot Adela')
icon = pygame.image.load('images/iconka.png').convert_alpha()
pygame.display.set_icon(icon)


bg = pygame.image.load('images/asd.jpg').convert_alpha()

walk_left = [
    pygame.transform.scale(pygame.image.load ('images/Left/sticker3.webp'),(120, 120)).convert_alpha(),
    pygame.transform.scale(pygame.image.load ('images/Left/sticker4.webp'),(120, 120)).convert_alpha(),
]
walk_right = [
    pygame.transform.scale(pygame.image.load ('images/Right/sticker1.webp'), (120, 120)).convert_alpha(),
    pygame.transform.scale(pygame.image.load ('images/Right/sticker2.webp'), (120, 120)).convert_alpha(),
]

ghost = pygame.image.load('images/ghost.png').convert_alpha()
ghost = pygame.transform.scale(ghost, (70, 70))
ghost_list_in_game = []

player_anim_count = 0
bg_x = 0

player_speed = 30
player_x = 50
player_y = 500

is_jump = False
jump_count = 10

bg_sounds = pygame.mixer.Sound('audio/angel.mp3')
bg_sounds.play()

ghost_timer = pygame.USEREVENT + 1
pygame.time.set_timer(ghost_timer, 5000)

bullet_left_ind = pygame.image.load('images/bullet2.png').convert_alpha()
ingame_label = pygame.font.Font('fonts/JetBrainsMono-ExtraBold.ttf', 30)
label = pygame.font.Font('fonts/JetBrainsMono-ExtraBold.ttf', 48)
lose_label = label.render('Вы проиграли!(' ,False,('Blue'))
restart_label = label.render('Начать заново!' ,False,('Green'))
restart_label_rect = restart_label.get_rect(topleft=(400, 460))


bullets_left = 5
bullet = pygame.image.load('images/bullet.png').convert_alpha()
bullets = []

gameplay = True

running = True
while running:

    screen.blit(bg, (bg_x, 0))
    screen.blit(bg, (bg_x + 1280, 0))


    if gameplay:
        player_rect = walk_left[0].get_rect(topleft=(player_x, player_y))

        if ghost_list_in_game:
            for (i, el) in enumerate(ghost_list_in_game):
                screen.blit(ghost, el)
                el.x -= 10

                if el.x < -10:
                    ghost_list_in_game.pop(i)

                if player_rect.colliderect(el):
                    gameplay = False


        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            screen.blit(walk_left[player_anim_count], (player_x, player_y))
        else:
            screen.blit(walk_right[player_anim_count], (player_x, player_y))

        if keys[pygame.K_LEFT] and player_x > 20:
            player_x -= player_speed
        elif keys[pygame.K_RIGHT]and player_x < 1100:
            player_x += player_speed
        if not is_jump:
            if keys[pygame.K_SPACE]:
                is_jump = True
        else:
            if jump_count >= -10:
                if jump_count > 0:
                    player_y -= (jump_count ** 2) / 2
                else:
                    player_y += (jump_count ** 2) / 2
                jump_count -= 1
            else:
                is_jump = False
                jump_count = 10



        if player_anim_count == 1:
            player_anim_count = 0
        else:
            player_anim_count += 1


        bg_x -= 2
        if bg_x == -1280:
            bg_x = 0

        if bullets:
            for (i ,el) in enumerate(bullets):
                screen.blit(bullet, (el.x, el.y))
                el.x += 10

                if el.x > 1300:
                    bullets.pop(i)

                if ghost_list_in_game:
                    for (index, ghost_el) in enumerate(ghost_list_in_game):
                        if el.colliderect(ghost_el):
                            ghost_list_in_game.pop(index)
                            bullets.pop(i)
            screen.blit(bullet_left_ind, (20, 20))
            bulets_left_count = ingame_label.render((str(bullets_left)), True, (0, 0, 0))
            screen.blit(bulets_left_count, (20, 20))
    else:
        screen.fill(('orange'))
        screen.blit(lose_label ,(400, 360))
        screen.blit(restart_label, restart_label_rect)


        mouse = pygame.mouse.get_pos()
        if restart_label_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
            gameplay = True
            player_x = 50
            ghost_list_in_game.clear()
            bullets.clear()

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
        if event.type == ghost_timer:
            ghost_list_in_game.append(ghost.get_rect(topleft=(1300, 550)))
        if gameplay and event.type == pygame.KEYUP and event.key == pygame.K_r and bullets_left >0:
            bullets.append(bullet.get_rect(topleft= (player_x + 20, player_y + 70)))
            bullets_left -= 1

    clock.tick(20)

