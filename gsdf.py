import pygame
import gombokfile

pygame.init()
pygame.display.set_caption('Legyen Ön is Milliomos!')
icon = pygame.image.load("pics\loim.jpg")
pygame.display.set_icon(icon)

run = True
screen = pygame.display.set_mode((800, 600))
gombok = gombokfile.Buttons()

jatek_elindult = False
nev = ""  # Változó a név tárolásához

clock = pygame.time.Clock()
FPS = 60

# Csatlakozó nevét és színét definiáló változók
input_box = pygame.Rect(100, 200, 140, 32)
color_inactive = pygame.Color('lightskyblue3')
color_active = pygame.Color('dodgerblue2')
color = color_inactive
active = False
text = ''
font = pygame.font.Font(None, 32)
text_surface = font.render(text, True, color)  # Itt hozd létre a text_surface változót
input_box.w = max(200, text_surface.get_width() + 10)
nev_bekerve = False  # Jelzi, hogy a név már bekérésre került-e

while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            if not jatek_elindult:
                if (gombok.start_button[0] <= pos[0] <= gombok.start_button[0] + gombok.SIZE[0] and
                    gombok.start_button[1] <= pos[1] <= gombok.start_button[1] + gombok.SIZE[1]):
                    jatek_elindult = True

        if not jatek_elindult:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if input_box.collidepoint(event.pos):
                    active = not active
                else:
                    active = False
                color = color_active if active else color_inactive
            if event.type == pygame.KEYDOWN:
                if active:
                    if event.key == pygame.K_RETURN:
                        nev = text
                        text = ''
                        active = False
                    elif event.key == pygame.K_BACKSPACE:
                        text = text[:-1]
                    else:
                        text += event.unicode

    screen.fill((0, 0, 0))

    if not jatek_elindult:
        screen.blit(gombok.start_image, gombok.start_button)
        screen.blit(gombok.leader_image, gombok.leader_button)
        screen.blit(gombok.exit_image, gombok.exit_button)
        if jatek_elindult and not nev_bekerve:
            text_surface = font.render(text, True, color)
            input_box.w = max(200, text_surface.get_width()+10)
        screen.blit(text_surface, (input_box.x+5, input_box.y+5))
        pygame.draw.rect(screen, color, input_box, 2)

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
