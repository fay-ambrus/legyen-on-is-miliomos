import pygame


class Buttons: #Menühöz tartozó gombok
    def __init__(self):
        self.start_button = (300, 200)
        self.leader_button = (300, 300)
        self.exit_button = (300, 400)
        self.SIZE = (100, 100)
        self.start_image = pygame.image.load("pics\start.jpg")
        self.leader_image = pygame.image.load("pics\leaderboarbutton.jpg")
        self.exit_image = pygame.image.load("pics\exitbutton.jpg")

        avalasz_image = pygame.image.load("pics/avalasz.png")
        bvalasz_image = pygame.image.load("pics/bvalasz.png")
        cvalasz_image = pygame.image.load("pics/cvalasz.png")
        dvalasz_image = pygame.image.load("pics/dvalasz.png")

        self.avalasz = avalasz_image
        self.bvalasz = bvalasz_image
        self.cvalasz = cvalasz_image
        self.dvalasz = dvalasz_image