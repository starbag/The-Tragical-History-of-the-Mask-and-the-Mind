
import pygame

from utils.helpers import int_to_roman
from ui.drawing import draw_shadowed_text, load_font


class MainMenu:

    def __init__(self, screen_width, screen_height, curr_act_n):

        self.screen_width = screen_width
        self.screen_height = screen_height

        self.curr_act_n = curr_act_n
        self.curr_act_r = int_to_roman(self.curr_act_n)

        # --------------------------------------------------
        # FONTS
        # --------------------------------------------------

        self.title_font = load_font(
            "../assets/fonts/Shakespeare First Folio Font.otf", 30
        )

        self.subtitle_font = load_font(
            "../assets/fonts/Shakespeare First Folio Font.otf", 21
        )

        self.font = load_font(
            "../assets/fonts/Shakespeare First Folio Font.otf", 32
        )

        self.footer_font = load_font(
            "../assets/fonts/Shakespeare First Folio Font.otf", 16
        )

        # --------------------------------------------------
        # MENU OPTIONS
        # --------------------------------------------------

        self.options = [
            f"Begin act {self.curr_act_r}",
            "Options",
            "Leave"
        ]

        self.selected_index = 0

        # --------------------------------------------------
        # MOUSE HOVER
        # --------------------------------------------------

        self.mouse_pos = (-1, -1)
        self.hovered_index = None

        self.option_offsets = [
            0.0 for _ in self.options
        ]

        self.hover_height = 6
        self.hover_animation_speed = 35

        # --------------------------------------------------
        # SELECTION ANIMATION
        # --------------------------------------------------

        self.selection_progress = [
            0.0 for _ in self.options
        ]

        # --------------------------------------------------
        # FADE ANIMATION
        # --------------------------------------------------

        self.menu_alpha = 0.0
        self.fade_speed = 350

        # --------------------------------------------------
        # COLORS
        # --------------------------------------------------

        self.gold = (245, 206, 34)
        self.muted_gold = (168, 139, 66)
        self.inactive = (133, 129, 139)
        self.shadow = (10, 8, 14)

        # --------------------------------------------------
        # BACKGROUND
        # --------------------------------------------------

        self.background = self._create_background()

    # ==================================================
    # BACKGROUND
    # ==================================================

    def _create_background(self):
        """Create a dark gothic theatre background."""

        surface = pygame.Surface(
            (self.screen_width, self.screen_height)
        )

        surface.fill((11, 10, 18))

        width = self.screen_width
        height = self.screen_height

        # Theatre curtains
        curtain_color = (39, 15, 27)

        pygame.draw.polygon(
            surface,
            curtain_color,
            [
                (0, 0),
                (width * 0.075, 0),
                (width * 0.12, height),
                (0, height)
            ]
        )

        pygame.draw.polygon(
            surface,
            curtain_color,
            [
                (width, 0),
                (width * 0.925, 0),
                (width * 0.88, height),
                (width, height)
            ]
        )

        # Curtain folds
        for i in range(4):

            x = int(width * (0.015 + i * 0.022))

            pygame.draw.line(
                surface,
                (57, 25, 37),
                (x, 0),
                (x + 15, height),
                2
            )

            x_right = width - x

            pygame.draw.line(
                surface,
                (57, 25, 37),
                (x_right, 0),
                (x_right - 15, height),
                2
            )

        # Outer decorative frame
        margin = 38

        pygame.draw.rect(
            surface,
            (81, 67, 47),
            (
                margin,
                margin,
                width - margin * 2,
                height - margin * 2
            ),
            1
        )

        # Inner decorative frame
        inner_margin = margin + 9

        pygame.draw.rect(
            surface,
            (48, 40, 42),
            (
                inner_margin,
                inner_margin,
                width - inner_margin * 2,
                height - inner_margin * 2
            ),
            1
        )

        # Corner ornaments
        ornament_color = (125, 98, 55)

        corners = [
            (margin, margin),
            (width - margin, margin),
            (margin, height - margin),
            (width - margin, height - margin)
        ]

        for x, y in corners:

            pygame.draw.polygon(
                surface,
                ornament_color,
                [
                    (x, y - 5),
                    (x + 5, y),
                    (x, y + 5),
                    (x - 5, y)
                ],
                1
            )

        # Subtle central divider
        center_x = width // 2
        divider_y = int(height * 0.385)

        pygame.draw.line(
            surface,
            (81, 67, 47),
            (center_x - 170, divider_y),
            (center_x + 170, divider_y),
            1
        )

        return surface

    # ==================================================
    # OPTION POSITION
    # ==================================================

    def _get_option_rect(self, index):
        """Return the clickable area of a menu option."""

        center_x = self.screen_width // 2

        start_y = int(self.screen_height * 0.49)
        spacing = int(self.screen_height * 0.085)

        y = start_y + index * spacing

        text_width = self.font.size(
            self.options[index]
        )[0]

        text_height = self.font.get_height()

        return pygame.Rect(
            center_x - text_width // 2 - 20,
            y - text_height // 2 - 10,
            text_width + 40,
            text_height + 20
        )

    # ==================================================
    # UPDATE
    # ==================================================

    def update(self, dt):
        """Update menu animations and mouse hover."""

        dt = max(0.0, min(dt, 0.1))

        # Fade-in animation
        self.menu_alpha = min(
            255.0,
            self.menu_alpha + self.fade_speed * dt
        )

        # Detect mouse hover
        self.hovered_index = None

        for i in range(len(self.options)):

            if self._get_option_rect(i).collidepoint(
                self.mouse_pos
            ):
                self.hovered_index = i
                break

        # Animation speed
        animation_factor = min(1.0, dt * 8)

        hover_factor = min(
            1.0,
            self.hover_animation_speed * dt
        )

        # Update selection and hover animations
        for i in range(len(self.options)):

            is_active = (
                i == self.selected_index
                or i == self.hovered_index
            )

            target_progress = 1.0 if is_active else 0.0

            self.selection_progress[i] += (
                target_progress - self.selection_progress[i]
            ) * animation_factor

            # Text movement
            target_offset = (
                -self.hover_height
                if i == self.hovered_index
                else 0.0
            )

            self.option_offsets[i] += (
                target_offset - self.option_offsets[i]
            ) * hover_factor

    # ==================================================
    # TEXT RENDERING
    # ==================================================

    def _render_text(
        self,
        surface,
        text,
        font,
        color,
        center,
        alpha=255
    ):
        """Render centered text with a subtle shadow."""

        text_surface = font.render(
            text,
            True,
            color
        )

        text_surface.set_alpha(int(alpha))

        rect = text_surface.get_rect(
            center=center
        )

        # Shadow
        shadow_surface = font.render(
            text,
            True,
            self.shadow
        )

        shadow_surface.set_alpha(
            int(alpha * 0.8)
        )

        surface.blit(
            shadow_surface,
            rect.move(2, 3)
        )

        surface.blit(
            text_surface,
            rect
        )

        return rect

    # ==================================================
    # TITLE
    # ==================================================

    def _draw_title(self, surface):
        """Render the game title and subtitle."""

        center_x = self.screen_width // 2

        max_width = self.screen_width * 0.85

        title_lines = [
            "THE TRAGICAL HISTORY",
            "OF THE MASK AND THE MIND"
        ]

        title_y = int(self.screen_height * 0.14)

        for line in title_lines:

            text_surface = self.title_font.render(
                line,
                True,
                self.muted_gold
            )

            # Fit title to available screen width
            if text_surface.get_width() > max_width:

                scale = max_width / text_surface.get_width()

                text_surface = pygame.transform.smoothscale(
                    text_surface,
                    (
                        int(text_surface.get_width() * scale),
                        int(text_surface.get_height() * scale)
                    )
                )

            text_surface.set_alpha(
                int(self.menu_alpha)
            )

            rect = text_surface.get_rect(
                center=(center_x, title_y)
            )

            # Title shadow
            shadow = text_surface.copy()

            shadow.fill(
                (10, 8, 14, 255),
                special_flags=pygame.BLEND_RGBA_MULT
            )

            shadow.set_alpha(
                int(self.menu_alpha * 0.8)
            )

            surface.blit(
                shadow,
                rect.move(2, 3)
            )

            surface.blit(
                text_surface,
                rect
            )

            title_y += text_surface.get_height() + 9

        # Subtitle
        self._render_text(
            surface,
            "— A Play in One Person —",
            self.subtitle_font,
            (147, 136, 154),
            (
                center_x,
                int(self.screen_height * 0.315)
            ),
            self.menu_alpha
        )

    # ==================================================
    # MENU OPTIONS
    # ==================================================

    def _draw_options(self, surface):
        """Render animated menu options."""

        center_x = self.screen_width // 2

        start_y = int(self.screen_height * 0.49)
        spacing = int(self.screen_height * 0.085)

        for i, option in enumerate(self.options):

            progress = self.selection_progress[i]

            inactive_color = pygame.Color(
                *self.inactive
            )

            active_color = pygame.Color(
                *self.gold
            )

            color = inactive_color.lerp(
                active_color,
                progress
            )

            y_pos = (
                start_y
                + i * spacing
                + self.option_offsets[i]
            )

            # Selected option glow
            if progress > 0.05:

                glow_surface = pygame.Surface(
                    (self.screen_width, 52),
                    pygame.SRCALPHA
                )

                pygame.draw.line(
                    glow_surface,
                    (
                        168,
                        139,
                        66,
                        int(45 * progress)
                    ),
                    (center_x - 105, 26),
                    (center_x + 105, 26),
                    1
                )

                surface.blit(
                    glow_surface,
                    (0, y_pos - 26)
                )

            # Option text
            self._render_text(
                surface,
                option,
                self.font,
                color,
                (center_x, y_pos),
                self.menu_alpha
            )

    # ==================================================
    # FOOTER
    # ==================================================

    def _draw_footer(self, surface):
        """Render the bottom decorative text."""

        self._render_text(
            surface,
            "A TALE OF MASKS, IDENTITY AND THE MIND",
            self.footer_font,
            (102, 93, 83),
            (
                self.screen_width // 2,
                int(self.screen_height * 0.89)
            ),
            self.menu_alpha
        )

    # ==================================================
    # DRAW
    # ==================================================

    def draw(self, surface):
        """Render the main menu."""

        surface.blit(
            self.background,
            (0, 0)
        )

        self._draw_title(surface)
        self._draw_options(surface)
        self._draw_footer(surface)

    # ==================================================
    # SELECTION
    # ==================================================

    def _confirm_selection(self):
        """Return the selected menu option."""

        return self.options[self.selected_index]

    # ==================================================
    # INPUT
    # ==================================================

    def handle_event(self, event):
        """Handle keyboard, mouse and gamepad navigation."""

        def move_up():
            self.selected_index = (
                self.selected_index - 1
            ) % len(self.options)

        def move_down():
            self.selected_index = (
                self.selected_index + 1
            ) % len(self.options)

        # --------------------------------------------------
        # Mouse movement
        # --------------------------------------------------

        if event.type == pygame.MOUSEMOTION:

            self.mouse_pos = event.pos
            return None

        # --------------------------------------------------
        # Mouse click
        # --------------------------------------------------

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                self.mouse_pos = event.pos

                for i in range(len(self.options)):

                    if self._get_option_rect(i).collidepoint(
                        event.pos
                    ):

                        self.selected_index = i

                        return self._confirm_selection()

            return None

        # --------------------------------------------------
        # Keyboard
        # --------------------------------------------------

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                move_up()

            elif event.key == pygame.K_DOWN:
                move_down()

            elif event.key == pygame.K_RETURN:
                return self._confirm_selection()

        # --------------------------------------------------
        # Gamepad D-Pad
        # --------------------------------------------------

        elif event.type == pygame.JOYHATMOTION:

            hat_x, hat_y = event.value

            if hat_y == 1:
                move_up()

            elif hat_y == -1:
                move_down()

        # --------------------------------------------------
        # Gamepad confirmation
        # --------------------------------------------------

        elif event.type == pygame.JOYBUTTONDOWN:

            if event.button == 0:
                return self._confirm_selection()

        return None
