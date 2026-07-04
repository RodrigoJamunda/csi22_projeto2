# Código para refatoração - Viagem Espacial

import pygame
import random
import time
from enum import Enum, auto

from background import Background
from player import Player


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


class Hazard:

    image = None
    x = None
    y = None

    def __init__(self, img, x, y):
        hazard_fig = pygame.image.load(img)
        hazard_fig.convert()
        hazard_fig = pygame.transform.scale(hazard_fig, (130, 130))
        self.image = hazard_fig
        self.x = x
        self.y = y

    # __init__()

    # Desenhar Hazard
    def draw(self, screen, x, y):
        screen.blit(self.image, (x, y))

    # draw()


# Hazard:


class Game:
    screen: pygame.Surface
    screen_size: tuple[int, int]
    width: int = 800
    height: int = 600
    run: bool = True
    background: Background
    player: Player
    hazard_1: Hazard
    hazard_2: Hazard
    hazard_3: Hazard
    hazard_4: Hazard
    hazard_5: Hazard
    render_text_bateulateral: pygame.Surface
    render_text_perdeu: pygame.Surface

    # movimento do Player
    DIREITA = pygame.K_RIGHT
    ESQUERDA = pygame.K_LEFT
    mudar_x = 0.0

    def __init__(self, size, fullscreen):
        """
        Função que inicializa o pygame, define a resolução da tela,
        caption, e desabilita o mouse.
        """

        pygame.init()

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )  # tamanho da tela
        self.screen_size = self.screen.get_size()

        pygame.mouse.set_visible(0)
        pygame.display.set_caption("Viagem Espacial")

        # fontes
        my_font = pygame.font.Font("Fonts/Fonte4.ttf", 100)

        # Mensagens para o jogador
        self.render_text_bateulateral = my_font.render(
            "COLISÃO!", 0, (255, 255, 255)
        )  # ("texto", opaco/transparente 0/1, cor do texto)
        self.render_text_perdeu = my_font.render(
            "GAME OVER!", 0, (255, 0, 0)
        )  # ("texto, opaco/transparente 0/1, cor do texto)

        self.event_handler = EventHandler()

    # init()

    def processActions(self, actions: list[PlayerAction]) -> None:
        for action in actions:
            match action:
                case PlayerAction.QUIT:
                    self.run = False

                # treat move in one direction and stop in the other as the same,
                # since they both change the velocity in the same direction
                case PlayerAction.MOVE_LEFT:
                    self.player.move_left()

                case PlayerAction.MOVE_RIGHT:
                    self.player.move_right()

                case PlayerAction.STOP_LEFT:
                    self.player.stop_left()

                case PlayerAction.STOP_RIGHT:
                    self.player.stop_right()

    # Desenha Hazard
    def draw_hazard(self, hzrd, x, y):
        if hzrd == 0:
            self.hazard_1.draw(self.screen, x, y)
        elif hzrd == 1:
            self.hazard_2.draw(self.screen, x, y)
        elif hzrd == 2:
            self.hazard_3.draw(self.screen, x, y)
        elif hzrd == 3:
            self.hazard_4.draw(self.screen, x, y)
        elif hzrd == 4:
            self.hazard_5.draw(self.screen, x, y)

    # draw_hazard()

    # Informa a quantidade de hazard que passaram e a Pontuação
    def score_card(self, screen, h_passou, score):
        font = pygame.font.SysFont(None, 35)
        passou = font.render("Passou: " + str(h_passou), True, (255, 255, 128))
        score = font.render("Score: " + str(score), True, (253, 231, 32))
        screen.blit(passou, (0, 50))
        screen.blit(score, (0, 100))

    # score_card()

    def loop(self):
        """
        Laço principal
        """
        score = 0
        h_passou = 0

        # variáveis para movimento de Plano de Fundo/Background
        velocidade_background = 5
        velocidade_hazard = 7

        faixaA_x = 375
        faixaA_y = 0
        hzrd = 0
        h_x = random.randrange(125, 660)
        h_y = -500

        # Info Hazard
        h_width = 130  # 55
        h_height = 130  # 120

        # Criar o Plano de fundo
        self.background = Background(velocidade_background)

        # Posicao do Player
        x = int((self.width - 56) / 2)
        y = self.height - 125
        movespeed = 3

        # Criar o Player
        self.player = Player(x, y, movespeed)

        # Criar Harzard_1
        self.hazard_1 = Hazard("Images/nave.png", h_x, h_y)

        # Criar Harzard_2
        self.hazard_2 = Hazard("Images/satelite.png", h_x, h_y)

        # Criar Harzard_3
        self.hazard_3 = Hazard("Images/cometa.png", h_x, h_y)

        # Criar Harzard_4
        self.hazard_4 = Hazard("Images/planeta.png", h_x, h_y)

        # Criar Harzard_5
        self.hazard_5 = Hazard("Images/ameaca.png", h_x, h_y)

        # Inicializamos o relogio e o dt que vai limitar o valor de FPS
        # frames por segundo do jogo
        clock = pygame.time.Clock()
        dt = 16

        # assim iniciamos o loop principal do programa
        while self.run:
            # TODO: tirar essa abominacao
            clock.tick(1000 / dt)

            self.background.update()

            self.background.draw(self.screen)

            actions = self.event_handler.processEvents()
            self.processActions(actions)

            self.player.update()
            self.player.draw(self.screen)

            # Mostrar score
            self.score_card(self.screen, h_passou, score)

            # Restrições do movimento do Player
            # Se o Player bate na lateral não é Game Over
            if self.player.pos.x > 760 - 92 or self.player.pos.x < 40 + 5:
                self.screen.blit(self.render_text_bateulateral, (80, 200))
                pygame.display.update()  # atualizar a tela
                time.sleep(3)
                self.loop()
                self.run = False

            # adicionando movimento ao hazard
            h_y = h_y + velocidade_hazard / 4
            self.draw_hazard(hzrd, h_x, h_y)
            h_y = h_y + velocidade_hazard

            # definindo onde hazard vai aparecer, recomeçando a posição do obstaculo e da faixa
            if h_y > self.height:
                h_y = 0 - h_height
                faixaA_y = 0
                h_x = random.randrange(125, 650 - h_height)
                hzrd = random.randint(0, 4)
                # determinando quantos hazard passaram e a pontuação
                h_passou = h_passou + 1
                score = h_passou * 10

            # restrições para o game over
            if self.player.pos.y < h_y + h_height:
                if self.player.pos.x > h_x or self.player.pos.x > h_x - 56:
                    if (
                        self.player.pos.x < h_x + h_width
                        or self.player.pos.x < h_x - 56
                    ):
                        self.screen.blit(self.render_text_perdeu, (80, 200))
                        pygame.display.update()
                        time.sleep(3)
                        self.run = False

            # atualizando a tela
            pygame.display.update()
            clock.tick(2000)

        # while self.run

    # loop()


# Game:


def main():
    # Cria o objeto game e chama o loop básico
    game = Game("resolution", "fullscreen")
    game.loop()


# main()

# Chama a função main
if __name__ == "__main__":
    main()
