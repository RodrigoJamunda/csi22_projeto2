import pygame

from constants import *


class Player:

    image: pygame.Surface
    pos: pygame.Vector2
    movespeed: int
    velocity_l: int
    velocity_r: int

    def __init__(self, x: int, y: int, movespeed: int) -> None:
        self.image = pygame.image.load("Images/player.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (PLAYER_WIDTH, PLAYER_HEIGHT))

        self.pos = pygame.Vector2(x, y)
        self.movespeed = movespeed
        self.velocity_l = self.velocity_r = 0

    def move_left(self) -> None:
        self.velocity_l = self.movespeed

    def move_right(self) -> None:
        self.velocity_r = self.movespeed

    def stop_left(self) -> None:
        self.velocity_l = 0

    def stop_right(self) -> None:
        self.velocity_r = 0

    def update(self) -> None:
        self.pos.x += self.velocity_r - self.velocity_l

    def draw(self, screen: pygame.Surface) -> None:
        screen.blit(self.image, self.pos)
