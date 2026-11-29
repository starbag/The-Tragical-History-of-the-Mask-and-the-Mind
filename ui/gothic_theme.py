import pygame

class GothicTheme:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        self.background = self._create_background()

    def _create_background(self):
        surface = pygame.Surface(
            (self.width, self.height)
        )

        surface.fill((11, 10, 18))

        # Theatre curtains
        curtain_color = (39, 15, 27)

        pygame.draw.polygon(
            surface,
            curtain_color,
            [
                (0, 0),
                (self.width * 0.09, 0),
                (self.width * 0.13, self.height),
                (0, self.height),
            ]
        )

        pygame.draw.polygon(
            surface,
            curtain_color,
            [
                (self.width, 0),
                (self.width * 0.91, 0),
                (self.width * 0.87, self.height),
                (self.width, self.height),
            ]
        )

        # Curtain folds
        fold_color = (57, 25, 37)

        for i in range(4):
            x = int(self.width * (0.02 + i * 0.025))

            pygame.draw_line(
                surface,
                fold_color,
                (x, 0),
                (x + 15, self.height),
                2,
            )

            x_right = self.width - x

            pygame.draw_line(
                surface,
                fold_color,
                (x_right, 0),
                (x_right - 15, self.height),
                2,
            )

            # Decorative frame
            frame_color = (81, 67, 47)
            margin = 28

            pygame.draw.rect(
                surface,
                frame_color,
                (
                    margin,
                    margin,
                    self.width - margin * 2,
                    self.height - margin * 2,
                ),
                1,
            )

            # Inner frame
            pygame.draw.rect(
                surface,
                (48, 40, 42),
                (
                    margin + 7,
                    margin + 7,
                    self.width - (margin + 7) * 2,
                    self.height - (margin + 7) * 2,
                ),
                1,
            )

            # Vignette
            vignette = pygame.Surface(
                (self.width, self.height),
                pygame.SRCALPHA,
            )

            for i in range(12):
                alpha = 8 + i * 3

                pygame.draw.rect(
                    vignette,
                    (0,0,0,alpha),
                    (
                        i * 12,
                        i * 12,
                        self.width - i * 24,
                        self.height - i * 24,
                    ),
                    12,
                )

                surface.blit(vignette, (0,0))
                return surface

    def draw(self, surface):
        surface.blit(self.background, (0, 0))