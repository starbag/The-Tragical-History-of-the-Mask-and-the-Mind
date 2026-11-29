
import pygame

from utils.enums import MenuAction
from ui.drawing import draw_shadowed_text, load_font


class SettingsMenu:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height

        # Fonts
        self.font = load_font(
            "../assets/fonts/Shakespeare First Folio Font.otf", 20
        )
        self.title_font = pygame.font.SysFont("Georgia", 30)
        self.tab_font = pygame.font.SysFont("Georgia", 20)
        self.small_font = pygame.font.SysFont("Georgia", 15)

        # Gothic color palette
        self.colors = {
            "background": (13, 9, 15),
            "burgundy": (48, 15, 25),
            "burgundy_light": (75, 24, 36),
            "gold": (190, 155, 91),
            "gold_bright": (226, 194, 125),
            "gold_dark": (105, 78, 43),
            "text": (190, 177, 151),
            "muted": (105, 96, 88),
            "shadow": (5, 3, 5),
            "panel": (23, 15, 20),
        }

        # Menu tabs
        self.tabs = [
            "Graphics",
            "Sound",
            "Controls",
            "Credits",
            "Exit"
        ]

        self.curr_tab = 0

        # Options
        self.graphics_options = [
            "Full screen: disabled",
            "Resolution: 800x600",
            "V-Sync: enabled"
        ]

        self.sound_options = [
            "Volume: 100%",
            "Music: on"
        ]

        self.controls_options = [
            "Control Devices: Keyboard",
            "Joystick: not detected"
        ]

        self.credits_options = ["View Credits Roll"]
        self.exit_options = ["Return to Main Menu"]

        self.selected_option = 0

        # Layout
        self.panel_rect = pygame.Rect(
            90,
            225,
            self.screen_width - 180,
            self.screen_height - 335
        )

        # Mouse hover
        self.mouse_pos = (-1, -1)
        self.hovered_tab = None
        self.hovered_option = None

        # Hover animation
        self.hover_height = 6
        self.hover_animation_speed = 35

        self.tab_offsets = [0.0 for _ in self.tabs]
        self.option_offsets = [0.0 for _ in range(3)]

    # --------------------------------------------------
    # OPTIONS
    # --------------------------------------------------

    def _get_current_options(self):
        tab_name = self.tabs[self.curr_tab]

        if tab_name == "Graphics":
            return self.graphics_options

        elif tab_name == "Sound":
            return self.sound_options

        elif tab_name == "Controls":
            return self.controls_options

        elif tab_name == "Credits":
            return self.credits_options

        elif tab_name == "Exit":
            return self.exit_options

        return []

    def _confirm_selection(self):
        tab_name = self.tabs[self.curr_tab]

        # Return to Main Menu
        if tab_name == "Exit":
            return MenuAction.BACK

        # Credits
        elif tab_name == "Credits":
            return MenuAction.SHOW_CREDITS

        # Graphics
        elif tab_name == "Graphics":

            if self.selected_option == 0:
                if "disabled" in self.graphics_options[0]:
                    self.graphics_options[0] = "Full screen: enabled"
                    return MenuAction.TOGGLE_FULL_SCREEN_ON

                else:
                    self.graphics_options[0] = "Full screen: disabled"
                    return MenuAction.TOGGLE_FULL_SCREEN_OFF

            elif self.selected_option == 1:
                if "800x600" in self.graphics_options[1]:
                    self.graphics_options[1] = "Resolution: 1024x768"
                    return MenuAction.RES_1024

                else:
                    self.graphics_options[1] = "Resolution: 800x600"
                    return MenuAction.RES_800

            elif self.selected_option == 2:
                if "enabled" in self.graphics_options[2]:
                    self.graphics_options[2] = "V-Sync: disabled"
                    return MenuAction.VSYNC_OFF

                else:
                    self.graphics_options[2] = "V-Sync: enabled"
                    return MenuAction.VSYNC_ON

        # Sound
        elif tab_name == "Sound":

            if self.selected_option == 0:

                if "100%" in self.sound_options[0]:
                    self.sound_options[0] = "Volume: 75%"
                    return MenuAction.VOLUME_75

                elif "75%" in self.sound_options[0]:
                    self.sound_options[0] = "Volume: 50%"
                    return MenuAction.VOLUME_50

                elif "50%" in self.sound_options[0]:
                    self.sound_options[0] = "Volume: 25%"
                    return MenuAction.VOLUME_25

                elif "25%" in self.sound_options[0]:
                    self.sound_options[0] = "Volume: 0%"
                    return MenuAction.VOLUME_0

                else:
                    self.sound_options[0] = "Volume: 100%"
                    return MenuAction.VOLUME_100

            elif self.selected_option == 1:

                if "on" in self.sound_options[1]:
                    self.sound_options[1] = "Music: off"
                    return MenuAction.MUSIC_OFF

                else:
                    self.sound_options[1] = "Music: on"
                    return MenuAction.MUSIC_ON

        # Controls
        elif tab_name == "Controls":

            if self.selected_option in (0, 1):

                if pygame.joystick.get_count() > 0:

                    if (
                        "not detected" in self.controls_options[1]
                        or "Keyboard" in self.controls_options[0]
                    ):
                        self.controls_options[0] = (
                            "Control Devices: Joystick"
                        )
                        self.controls_options[1] = "Joystick: active"

                        return MenuAction.USE_JOYSTICK

                    else:
                        self.controls_options[0] = (
                            "Control Devices: Keyboard"
                        )
                        self.controls_options[1] = (
                            "Joystick: detected (inactive)"
                        )

                        return MenuAction.USE_KEYBOARD

                else:
                    self.controls_options[1] = "Joystick: not detected"

        return None

    # --------------------------------------------------
    # LAYOUT HELPERS
    # --------------------------------------------------

    def _get_tab_rect(self, index):
        margin = 85
        available_width = self.screen_width - margin * 2
        tab_width = available_width / len(self.tabs)

        return pygame.Rect(
            int(margin + tab_width * index + 5),
            152,
            int(tab_width - 10),
            35
        )

    def _get_option_rect(self, index):
        """Calculate option positions dynamically and center them."""

        panel = self.panel_rect
        options = self._get_current_options()

        count = len(options)

        if count == 0:
            return pygame.Rect(0, 0, 0, 0)

        # Available vertical space below the separator
        top = panel.top + 115
        bottom = panel.bottom - 35

        if count == 1:
            center_y = (top + bottom) // 2

        else:
            spacing = min(
                76,
                (bottom - top) / (count - 1)
            )

            total_height = spacing * (count - 1)
            start_y = (top + bottom - total_height) / 2

            center_y = int(start_y + index * spacing)

        return pygame.Rect(
            panel.left + 55,
            center_y - 24,
            panel.width - 110,
            48
        )

    # --------------------------------------------------
    # ANIMATION
    # --------------------------------------------------

    def update(self, dt):
        """Update mouse hover and smooth animations."""

        mouse_x, mouse_y = self.mouse_pos

        self.hovered_tab = None
        self.hovered_option = None

        # Detect hovered tab
        for i in range(len(self.tabs)):
            if self._get_tab_rect(i).collidepoint(mouse_x, mouse_y):
                self.hovered_tab = i
                break

        # Detect hovered option
        for i in range(len(self._get_current_options())):
            if self._get_option_rect(i).collidepoint(mouse_x, mouse_y):
                self.hovered_option = i
                break

        animation_factor = min(
            1.0,
            self.hover_animation_speed * dt
        )

        # Animate tabs
        for i in range(len(self.tabs)):
            target = (
                -self.hover_height
                if i == self.hovered_tab
                else 0.0
            )

            self.tab_offsets[i] += (
                target - self.tab_offsets[i]
            ) * animation_factor

        # Animate options
        for i in range(len(self.option_offsets)):
            target = (
                -self.hover_height
                if i == self.hovered_option
                else 0.0
            )

            self.option_offsets[i] += (
                target - self.option_offsets[i]
            ) * animation_factor

    # --------------------------------------------------
    # INPUT
    # --------------------------------------------------

    def handle_event(self, event):
        """Handle keyboard, mouse and gamepad input."""

        # Mouse movement
        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
            return None

        # Mouse clicks
        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:
                self.mouse_pos = event.pos

                # Tab click
                for i in range(len(self.tabs)):
                    if self._get_tab_rect(i).collidepoint(event.pos):
                        self.curr_tab = i
                        self.selected_option = 0
                        return None

                # Option click
                for i in range(len(self._get_current_options())):
                    if self._get_option_rect(i).collidepoint(event.pos):
                        self.selected_option = i
                        return self._confirm_selection()

            return None

        # Keyboard navigation
        def move_left():
            self.curr_tab = (
                self.curr_tab - 1
            ) % len(self.tabs)

            self.selected_option = 0

        def move_right():
            self.curr_tab = (
                self.curr_tab + 1
            ) % len(self.tabs)

            self.selected_option = 0

        def move_up():
            current_opts = self._get_current_options()

            if current_opts:
                self.selected_option = (
                    self.selected_option - 1
                ) % len(current_opts)

        def move_down():
            current_opts = self._get_current_options()

            if current_opts:
                self.selected_option = (
                    self.selected_option + 1
                ) % len(current_opts)

        # Keyboard
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                return MenuAction.BACK

            elif event.key == pygame.K_LEFT:
                move_left()

            elif event.key == pygame.K_RIGHT:
                move_right()

            elif event.key == pygame.K_UP:
                move_up()

            elif event.key == pygame.K_DOWN:
                move_down()

            elif event.key == pygame.K_RETURN:
                return self._confirm_selection()

        # Gamepad D-Pad
        elif event.type == pygame.JOYHATMOTION:

            hat_x, hat_y = event.value

            if hat_y == 1:
                move_up()

            elif hat_y == -1:
                move_down()

            elif hat_x == -1:
                move_left()

            elif hat_x == 1:
                move_right()

        # Gamepad buttons
        elif event.type == pygame.JOYBUTTONDOWN:

            if event.button == 0:
                return self._confirm_selection()

            elif event.button == 1:
                return MenuAction.BACK

        return None

    # --------------------------------------------------
    # DRAWING HELPERS
    # --------------------------------------------------

    def _draw_frame(self, surface, rect, color=None):
        """Draw a decorative double gold frame."""

        if color is None:
            color = self.colors["gold_dark"]

        pygame.draw.rect(
            surface,
            color,
            rect,
            1
        )

        inner_rect = rect.inflate(-8, -8)

        pygame.draw.rect(
            surface,
            self.colors["gold_dark"],
            inner_rect,
            1
        )

        corners = [
            (rect.left, rect.top),
            (rect.right - 1, rect.top),
            (rect.left, rect.bottom - 1),
            (rect.right - 1, rect.bottom - 1)
        ]

        for x, y in corners:
            pygame.draw.circle(
                surface,
                self.colors["gold"],
                (x, y),
                2
            )

    # --------------------------------------------------
    # BACKGROUND
    # --------------------------------------------------

    def _draw_background(self, surface):
        surface.fill(self.colors["background"])

        curtain_width = 34

        # Left curtain
        pygame.draw.rect(
            surface,
            self.colors["burgundy"],
            (0, 0, curtain_width, self.screen_height)
        )

        # Right curtain
        pygame.draw.rect(
            surface,
            self.colors["burgundy"],
            (
                self.screen_width - curtain_width,
                0,
                curtain_width,
                self.screen_height
            )
        )

        # Curtain folds
        for x in range(8, curtain_width, 12):

            pygame.draw.line(
                surface,
                self.colors["burgundy_light"],
                (x, 0),
                (x, self.screen_height),
                2
            )

            right_x = self.screen_width - x

            pygame.draw.line(
                surface,
                self.colors["burgundy_light"],
                (right_x, 0),
                (right_x, self.screen_height),
                2
            )

        # Main frame
        frame = pygame.Rect(
            65,
            25,
            self.screen_width - 130,
            self.screen_height - 50
        )

        self._draw_frame(surface, frame)

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    def _draw_header(self, surface):
        """Draw the settings title and subtitle."""

        center_x = self.screen_width // 2

        draw_shadowed_text(
            surface,
            "OPTIONS",
            self.title_font,
            self.colors["gold_bright"],
            self.colors["shadow"],
            center_x,
            58,
            center=True
        )

        draw_shadowed_text(
            surface,
            "THE ART OF CONFIGURATION",
            self.small_font,
            self.colors["muted"],
            self.colors["shadow"],
            center_x,
            93,
            center=True
        )

        pygame.draw.line(
            surface,
            self.colors["gold_dark"],
            (85, 125),
            (self.screen_width - 85, 125),
            1
        )

        pygame.draw.circle(
            surface,
            self.colors["gold"],
            (center_x, 125),
            3
        )

    # --------------------------------------------------
    # TABS
    # --------------------------------------------------

    def _draw_tabs(self, surface):
        """Draw centered navigation tabs with hover animation."""

        for i, tab in enumerate(self.tabs):

            tab_rect = self._get_tab_rect(i)

            is_selected = i == self.curr_tab
            is_hovered = i == self.hovered_tab

            # Move the frame together with its text
            offset = self.tab_offsets[i]

            animated_rect = tab_rect.move(0, round(offset))

            if is_selected or is_hovered:

                pygame.draw.rect(
                    surface,
                    self.colors["burgundy"],
                    animated_rect
                )

                self._draw_frame(
                    surface,
                    animated_rect,
                    self.colors["gold"]
                )

                color = self.colors["gold_bright"]

            else:
                color = self.colors["muted"]

            draw_shadowed_text(
                surface,
                tab,
                self.tab_font,
                color,
                self.colors["shadow"],
                animated_rect.centerx,
                animated_rect.centery,
                center=True
            )

    # --------------------------------------------------
    # OPTIONS PANEL
    # --------------------------------------------------

    def _draw_options_panel(self, surface):

        panel = self.panel_rect

        pygame.draw.rect(
            surface,
            self.colors["panel"],
            panel
        )

        self._draw_frame(
            surface,
            panel,
            self.colors["gold_dark"]
        )

        # Section title
        section_title = self.tabs[self.curr_tab].upper()

        draw_shadowed_text(
            surface,
            section_title,
            self.title_font,
            self.colors["gold"],
            self.colors["shadow"],
            panel.centerx,
            panel.top + 35,
            center=True
        )

        # Separator
        separator_y = panel.top + 75

        pygame.draw.line(
            surface,
            self.colors["gold_dark"],
            (panel.left + 55, separator_y),
            (panel.right - 55, separator_y),
            1
        )

        # Options
        current_opts = self._get_current_options()

        for i, option in enumerate(current_opts):

            option_rect = self._get_option_rect(i)

            is_selected = i == self.selected_option
            is_hovered = i == self.hovered_option

            if is_selected or is_hovered:

                pygame.draw.rect(
                    surface,
                    self.colors["burgundy"],
                    option_rect
                )

                pygame.draw.rect(
                    surface,
                    self.colors["gold"],
                    option_rect,
                    1
                )

                color = self.colors["gold_bright"]

            else:
                color = self.colors["text"]

            draw_shadowed_text(
                surface,
                option,
                self.font,
                color,
                self.colors["shadow"],
                option_rect.centerx,
                option_rect.centery + self.option_offsets[i],
                center=True
            )

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    def _draw_footer(self, surface):

        footer_text = (
            "ARROWS: NAVIGATE     ENTER: SELECT     ESC: BACK"
        )

        draw_shadowed_text(
            surface,
            footer_text,
            self.small_font,
            self.colors["muted"],
            self.colors["shadow"],
            self.screen_width // 2,
            self.screen_height - 42,
            center=True
        )

    # --------------------------------------------------
    # MAIN DRAW
    # --------------------------------------------------

    def draw(self, surface):

        self._draw_background(surface)
        self._draw_header(surface)
        self._draw_tabs(surface)
        self._draw_options_panel(surface)
        self._draw_footer(surface)
