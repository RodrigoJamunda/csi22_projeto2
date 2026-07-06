# Código para refatoração - Viagem Espacial

import sys
import pygame
import time
from enum import Enum, auto

from constants import *
from background import Background
from player import Player
from hazard import Hazard, HazardFactory


class PlayerAction(Enum):
    QUIT = auto()
    MOVE_LEFT = auto()
    MOVE_RIGHT = auto()
    STOP_LEFT = auto()
    STOP_RIGHT = auto()


class EventHandler:

    keydown_map: dict[int, PlayerAction]
    keyup_map: dict[int, PlayerAction]

    def __init__(self) -> None:
        self.keydown_map = {
            pygame.K_LEFT: PlayerAction.MOVE_LEFT,
            pygame.K_RIGHT: PlayerAction.MOVE_RIGHT,
        }

        self.keyup_map = {
            pygame.K_LEFT: PlayerAction.STOP_LEFT,
            pygame.K_RIGHT: PlayerAction.STOP_RIGHT,
        }

    def processEvents(self) -> list[PlayerAction]:
        actions: list[PlayerAction] = []

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                actions.append(PlayerAction.QUIT)

            elif event.type == pygame.KEYDOWN:
                if event.key in self.keydown_map:
                    actions.append(self.keydown_map[event.key])

            elif event.type == pygame.KEYUP:
                if event.key in self.keyup_map:
                    actions.append(self.keyup_map[event.key])

        return actions


class ColisionManager:
    def __init__(self) -> None:
        pass

    def checkPlayerToMargin(self, player: Player, background: Background) -> bool:
        return player.hitbox.colliderect(
            background.hitbox_l
        ) or player.hitbox.colliderect(background.hitbox_r)

    def checkPlayerToHazard(self, player: Player, hazard: Hazard) -> bool:
        return player.hitbox.colliderect(hazard.hitbox)


class Game:
    screen: pygame.Surface
    screen_size: tuple[int, int]
    run: bool = True
    background: Background
    player: Player
    hazard: Hazard
    render_text_bateulateral: pygame.Surface
    render_text_perdeu: pygame.Surface

    def __init__(self):
        """
        Função que inicializa o pygame, define a resolução da tela,
        caption, e desabilita o mouse.
        """

        pygame.display.init()
        pygame.font.init()

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

        pygame.mouse.set_visible(0)
        pygame.display.set_caption("Viagem Espacial")

        self.font_scoreboard = pygame.font.Font(None, 35)
        self.main_font = pygame.font.Font("Fonts/FonteMain.ttf", 100)

        self.clock = pygame.time.Clock()

        self.event_handler = EventHandler()
        self.hazard_factory = HazardFactory()
        self.collision_manager = ColisionManager()

        self.background = Background(velocity=BACKGROUND_VELOCITY)

        self.player = Player(movespeed=PLAYER_MOVESPEED)

        self.hazard = self.hazard_factory.buildRandomHazard(y_start=HAZARD_Y_INITIAL)

        self.passed = 0

    def processActions(self, actions: list[PlayerAction]) -> None:
        for action in actions:
            match action:
                case PlayerAction.QUIT:
                    self.run = False

                case PlayerAction.MOVE_LEFT:
                    self.player.move_left()

                case PlayerAction.MOVE_RIGHT:
                    self.player.move_right()

                case PlayerAction.STOP_LEFT:
                    self.player.stop_left()

                case PlayerAction.STOP_RIGHT:
                    self.player.stop_right()

    def renderScoreCard(self, screen: pygame.Surface, passed: int):
        score = passed * 10

        passou = self.font_scoreboard.render(
            f"Passou: {self.passed}", ENABLE_ANTIALIASING, LIGHT_YELLOW
        )
        score = self.font_scoreboard.render(
            f"Score: {score}", ENABLE_ANTIALIASING, DARK_YELLOW
        )

        screen.blit(passou, SCOREBOARD_PASSED_POS)
        screen.blit(score, SCOREBOARD_SCORE_POS)

    def collisionMessage(self):
        text = self.main_font.render("COLISÃO!", ENABLE_ANTIALIASING, WHITE)

        text_rect = text.get_rect()
        text_rect.center = self.screen.get_rect().center

        self.screen.blit(text, text_rect)

    def gameOverMessage(self):
        text = self.main_font.render("GAME OVER!", ENABLE_ANTIALIASING, RED)

        text_rect = text.get_rect()
        text_rect.center = self.screen.get_rect().center

        self.screen.blit(text, text_rect)

        self.run = False

    def reset(self):
        self.player.reset()
        self.hazard = self.hazard_factory.buildRandomHazard(y_start=HAZARD_Y_INITIAL)
        self.passed = 0

    def loop(self):
        """
        Laço principal
        """

        actions = self.event_handler.processEvents()
        self.processActions(actions)

        self.background.update()
        self.player.update()
        self.hazard.update()

        self.background.draw(self.screen)
        self.player.draw(self.screen)
        self.hazard.draw(self.screen)

        self.renderScoreCard(self.screen, self.passed)

        if self.hazard.pos.y > SCREEN_HEIGHT:
            self.hazard = self.hazard_factory.buildRandomHazard()
            self.passed += 1

        # collision
        if self.collision_manager.checkPlayerToMargin(self.player, self.background):
            self.collisionMessage()
            pygame.display.update()
            self.clock.tick(DEFAULT_FPS)

            time.sleep(MESSAGE_TIMEOUT)

            self.reset()
            return

        # game over
        if self.collision_manager.checkPlayerToHazard(self.player, self.hazard):
            self.gameOverMessage()

            pygame.display.update()
            self.clock.tick(DEFAULT_FPS)

            time.sleep(MESSAGE_TIMEOUT)

            self.run = False
            return

        pygame.display.update()
        self.clock.tick(DEFAULT_FPS)


def main():
    game = Game()

    while game.run:
        game.loop()

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
