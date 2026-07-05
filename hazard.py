import pygame
from enum import Enum, auto
import random

from constants import *


class HazardType(Enum):
    SHIP = auto()
    SATELITE = auto()
    COMET = auto()
    PLANET = auto()
    GALAXY = auto()


class Hazard:
    image: pygame.Surface
    pos: pygame.Vector2

    movespeed: int

    hitbox: pygame.Rect

    def __init__(self, x: int, y: int, movespeed: int, image: pygame.Surface):
        self.pos = pygame.Vector2(x, y)
        self.movespeed = movespeed

        self.image = image
        self.hitbox = self.image.get_rect(topleft=self.pos)

    def update(self):
        self.pos.y += self.movespeed
        self.hitbox.top += self.movespeed

    def draw(self, screen):
        screen.blit(self.image, self.pos)


class HazardFactory:
    images: dict[HazardType, pygame.Surface]

    def __init__(self) -> None:
        self.images = {}
        self.loadImage(HazardType.SHIP, path=HAZARD_SHIP_IMAGE_PATH)
        self.loadImage(HazardType.SATELITE, path=HAZARD_SATELITE_IMAGE_PATH)
        self.loadImage(HazardType.COMET, path=HAZARD_COMET_IMAGE_PATH)
        self.loadImage(HazardType.PLANET, path=HAZARD_PLANET_IMAGE_PATH)
        self.loadImage(HazardType.GALAXY, path=HAZARD_GALAXY_IMAGE_PATH)

    def loadImage(self, hazard_type: HazardType, path: str):
        image = pygame.image.load(path).convert_alpha()
        image = pygame.transform.scale(image, (HAZARD_WIDTH, HAZARD_HEIGHT))

        self.images[hazard_type] = image

    def buildHazard(self, hazard_type: HazardType, y_start: int) -> Hazard:
        image = self.images[hazard_type]
        x_start = random.randrange(HAZARD_X_RANGE_START, HAZARD_X_RANGE_END)

        return Hazard(x=x_start, y=y_start, movespeed=HAZARD_MOVESPEED, image=image)

    def buildRandomHazard(self, y_start: int = -HAZARD_HEIGHT):
        hazard_type = random.choice(list(HazardType))

        return self.buildHazard(hazard_type, y_start)
