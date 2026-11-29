
import os
import pygame


def draw_shadowed_text(
    surface: pygame.Surface,
    text: str,
    font: pygame.font.Font,
    text_color: tuple,
    shadow_color: tuple,
    x_pos: int,
    y_pos: int,
    center: bool = False
) -> None:
    """Draw text with a subtle shadow."""

    shadow_surface = font.render(
        text, True, shadow_color
    )

    text_surface = font.render(
        text, True, text_color
    )

    shadow_rect = shadow_surface.get_rect()
    text_rect = text_surface.get_rect()

    if center:
        shadow_rect.center = (x_pos + 2, y_pos + 2)
        text_rect.center = (x_pos, y_pos)
    else:
        shadow_rect.topleft = (x_pos + 2, y_pos + 2)
        text_rect.topleft = (x_pos, y_pos)

    surface.blit(shadow_surface, shadow_rect)
    surface.blit(text_surface, text_rect)


def load_font(
    filename: str,
    size: int
) -> pygame.font.Font:
    """Load a custom font or fall back to Georgia."""

    if os.path.exists(filename):
        return pygame.font.Font(filename, size)

    return pygame.font.SysFont("Georgia", size)


def draw_panel(
    surface: pygame.Surface,
    color: tuple,
    border_color: tuple,
    rect: pygame.Rect,
    border_width: int = 2
) -> None:
    """Draw a panel with a border."""

    pygame.draw.rect(surface, color, rect)

    pygame.draw.rect(
        surface,
        border_color,
        rect,
        border_width
    )
