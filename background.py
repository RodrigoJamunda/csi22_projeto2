import pygame


class Background:
    """
    Esta classe define o Plano de Fundo do jogo
    """

    image_background: pygame.Surface
    image_margin_l: pygame.Surface
    image_margin_r: pygame.Surface

    pos_background: pygame.Vector2
    pos_margin_l: pygame.Vector2
    pos_margin_r: pygame.Vector2

    def __init__(self, velocity) -> None:
        self.velocity = velocity

        self.image_background = pygame.image.load("Images/background.png").convert()

        self.image_margin_l = pygame.image.load("Images/margin_1.png").convert()
        self.image_margin_l = pygame.transform.scale(self.image_margin_l, (60, 600))

        self.image_margin_r = pygame.image.load("Images/margin_2.png").convert()
        self.image_margin_r = pygame.transform.scale(self.image_margin_r, (60, 600))

        # TODO: change these magic numbers
        self.pos_background = pygame.Vector2(0, 0)
        self.pos_margin_l = pygame.Vector2(0, 0)
        self.pos_margin_r = pygame.Vector2(740, 0)  # screen_width - margin_width

    def update_pos(self, pos: pygame.Vector2, velocity: int, image_height: int) -> None:

        pos.y += velocity
        if pos.y >= image_height:
            pos.y -= image_height

    def update(self) -> None:
        self.update_pos(
            self.pos_background, self.velocity, self.image_background.get_height()
        )

        self.update_pos(
            self.pos_margin_l, self.velocity, self.image_margin_l.get_height()
        )

        self.update_pos(
            self.pos_margin_r, self.velocity, self.image_margin_r.get_height()
        )

    def draw(self, screen) -> None:
        self.draw_image(screen, self.image_background, self.pos_background)
        self.draw_image(screen, self.image_margin_l, self.pos_margin_l)
        self.draw_image(screen, self.image_margin_r, self.pos_margin_r)

    def draw_image(
        self, screen: pygame.Surface, image: pygame.Surface, pos: pygame.Vector2
    ):
        # draw current position
        screen.blit(image, pos)

        # draw previous position to ensure seamlessness,
        # subtract 0.01 to ensure images merge
        screen.blit(image, pos - pygame.Vector2(0, image.get_height() - 0.01))
