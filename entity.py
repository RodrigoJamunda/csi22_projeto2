import pygame

from constants import *


class Entity:

    image: pygame.Surface
    pos: pygame.Vector2

    movespeed: int

    hitbox: pygame.Rect

    def __init__(
        self,
        movespeed: int,
        image: pygame.Surface,
        pos: pygame.Vector2 = pygame.Vector2(0, 0),
    ) -> None:
        self.pos = pos
        self.movespeed = movespeed
        self.image = image

        self.hitbox = self.image.get_rect(topleft=self.pos)

    def update(self) -> None:
        pass

    def draw(self, screen: pygame.Surface) -> None:
        screen.blit(self.image, self.pos)
