import pygame

from constants import *
from entity import Entity


class Player(Entity):

    velocity_l: int
    velocity_r: int

    def __init__(self, movespeed: int) -> None:
        image = pygame.image.load(PLAYER_IMAGE_PATH).convert_alpha()
        image = pygame.transform.scale(image, (PLAYER_WIDTH, PLAYER_HEIGHT))

        super().__init__(movespeed=movespeed, image=image)
        self.reset()

        self.movespeed = movespeed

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
        self.hitbox.left += self.velocity_r - self.velocity_l

    def reset(self):
        x_start = (SCREEN_WIDTH - PLAYER_WIDTH) // 2
        y_start = PLAYER_Y_START

        self.pos = pygame.Vector2(x_start, y_start)
        self.velocity_l = self.velocity_r = 0
        self.hitbox = self.image.get_rect(topleft=self.pos)
