
import pygame

from utils.enums import GameState, MenuAction
from menus.main_menu import MainMenu
from menus.settings_menu import SettingsMenu
from menus.credits_menu import CreditsMenu
from managers.settings_manager import SettingsManager


class StateManager:
    """Manages application states, views, and delegates events."""

    def __init__(
        self,
        screen: pygame.Surface,
        screen_width: int,
        screen_height: int,
        current_act: int
    ):

        self.screen = screen
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.current_act = current_act

        # Current game state
        self.state = GameState.MENU

        # Initialize menus and managers
        self.main_menu = MainMenu(
            self.screen_width,
            self.screen_height,
            self.current_act
        )

        self.settings_menu = SettingsMenu(
            self.screen_width,
            self.screen_height
        )

        self.settings_manager = SettingsManager(
            self.screen_width,
            self.screen_height
        )

        self.credits_menu = CreditsMenu(
            self.screen_width,
            self.screen_height,
            self.settings_manager
        )

    def handle_event(self, event: pygame.event.Event) -> bool:
        """Handle events based on the active game state."""

        action = None

        # Main Menu
        if self.state == GameState.MENU:

            action = self.main_menu.handle_event(event)

            if action == f"Begin act {self.main_menu.curr_act_r}":
                self.state = GameState.GAME

            elif action == "Options":
                self.state = GameState.SETTINGS

            elif action == "Leave":
                return False

        # Settings Menu
        elif self.state == GameState.SETTINGS:

            action = self.settings_menu.handle_event(event)

            if action == MenuAction.BACK:
                self.state = GameState.MENU

            elif action == MenuAction.SHOW_CREDITS:
                self.state = GameState.CREDITS
                self.credits_menu.reset_scroll()

            else:
                # Apply settings changes
                new_screen = self.settings_manager.apply_action(action)

                if new_screen:
                    self.screen = new_screen

        # Credits
        elif self.state == GameState.CREDITS:

            action = self.credits_menu.handle_event(event)

            if action == MenuAction.BACK:
                self.state = GameState.SETTINGS
                self.credits_menu.reset_scroll()

        # Game
        elif self.state == GameState.GAME:

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.state = GameState.MENU

        return True

    def update_and_draw(self, dt: float = 1 / 60):
        """Update and render the active screen state."""

        # Main Menu
        if self.state == GameState.MENU:

            self.main_menu.update(dt)
            self.main_menu.draw(self.screen)

        # Settings Menu
        elif self.state == GameState.SETTINGS:

            self.settings_menu.update(dt)
            self.settings_menu.draw(self.screen)

        # Credits
        elif self.state == GameState.CREDITS:

            self.credits_menu.update()
            self.credits_menu.draw(self.screen)

        # Game
        elif self.state == GameState.GAME:

            self.screen.fill((20, 10, 30))

            font = pygame.font.SysFont("Arial", 20)

            txt = font.render(
                f"Act {self.current_act}",
                True,
                (200, 200, 200)
            )

            self.screen.blit(txt, (10, 10))
