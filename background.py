import pygame

from constants import *


class Background:

    image_background: pygame.Surface
    image_margin_l: pygame.Surface
    image_margin_r: pygame.Surface

    pos_background: pygame.Vector2
    pos_margin_l: pygame.Vector2
    pos_margin_r: pygame.Vector2

    hitbox_l: pygame.Rect
    hitbox_r: pygame.Rect

    def __init__(self, velocity) -> None:
        self.velocity = velocity

        self.image_background = pygame.image.load("Images/background.png").convert()

        self.image_margin_l = pygame.image.load("Images/margin_1.png").convert()
        self.image_margin_l = pygame.transform.scale(
            self.image_margin_l, (MARGIN_WIDTH, MARGIN_HEIGHT)
        )

        self.image_margin_r = pygame.image.load("Images/margin_2.png").convert()
        self.image_margin_r = pygame.transform.scale(
            self.image_margin_r, (MARGIN_WIDTH, MARGIN_HEIGHT)
        )

        self.pos_background = pygame.Vector2(0, 0)
        self.pos_margin_l = pygame.Vector2(0, 0)
        self.pos_margin_r = pygame.Vector2(SCREEN_WIDTH - MARGIN_WIDTH, 0)

        self.hitbox_l = pygame.Rect(self.pos_margin_l, (MARGIN_WIDTH, SCREEN_HEIGHT))
        self.hitbox_r = pygame.Rect(self.pos_margin_r, (MARGIN_WIDTH, SCREEN_HEIGHT))

    def updatePos(self, pos: pygame.Vector2, velocity: int, image_height: int) -> None:

        pos.y += velocity
        if pos.y >= image_height:
            pos.y -= image_height

    def update(self) -> None:
        self.updatePos(
            self.pos_background, self.velocity, self.image_background.get_height()
        )

        self.updatePos(
            self.pos_margin_l, self.velocity, self.image_margin_l.get_height()
        )

        self.updatePos(
            self.pos_margin_r, self.velocity, self.image_margin_r.get_height()
        )

    def draw(self, screen) -> None:
        self.drawImage(screen, self.image_background, self.pos_background)
        self.drawImage(screen, self.image_margin_l, self.pos_margin_l)
        self.drawImage(screen, self.image_margin_r, self.pos_margin_r)

    def drawImage(
        self, screen: pygame.Surface, image: pygame.Surface, pos: pygame.Vector2
    ):
        # draw current position
        screen.blit(image, pos)

        # draw previous position to ensure seamlessness,
        # subtract EPS to ensure images merge
        screen.blit(image, pos - pygame.Vector2(0, image.get_height() - EPS_RENDERING))
