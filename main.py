
import pygame

from core.state_manager import StateManager
from utils.helpers import int_to_roman


# Initialize pygame modules
pygame.init()
pygame.font.init()
pygame.joystick.init()


# Display settings
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600

screen = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

current_act = 1

pygame.display.set_caption(
    f"The Tragical History of the Mask and the Mind - Act {int_to_roman(current_act)}"
)


# Game clock
clock = pygame.time.Clock()


# Initialize StateManager
state_manager = StateManager(
    screen,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    current_act
)


# Controller detection
if pygame.joystick.get_count() > 0:

    joystick = pygame.joystick.Joystick(0)
    joystick.init()

    state_manager.settings_menu.controls_options[1] = "Joystick: detected"


# Main game loop
running = True

while running:

    # Calculate delta time (seconds)
    dt = clock.tick(60) / 1000.0

    # Event handling
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
            break

        running = state_manager.handle_event(event)

        if not running:
            break

    if not running:
        break

    # Update and render active state
    state_manager.update_and_draw(dt)

    # Display rendered frame
    pygame.display.flip()


# Cleanup
pygame.quit()
