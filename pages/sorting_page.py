# pages/sorting_page.py

import pygame

from settings import (
    WHITE, BLACK, DARK_BG, PANEL,
    BLUE, GREEN, YELLOW, RED, GRAY
)
from ui.button import Button
from structures.sorting import SortingArray

class SortingPage:
    def __init__(self, app):
        self.app = app

        self.title_font = pygame.font.SysFont("arial", 46, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

        self.sorting_array = SortingArray()

        self.selected_algorithm = None

        self.algorithm_info = {
            "bubble": {
                "name": "Bubble Sort",
                "description": "Bubble Sort compares adjacent values and swaps them when needed."
            },
            "selection": {
                "name": "Selection Sort",
                "description": "Selection Sort repeatedly finds the minimum value and moves it to the front."
            },
            "insertion": {
                "name": "Insertion Sort",
                "description": "Insertion Sort moves each value left until it reaches the correct position."
            }
        }

        self.algorithm_buttons = {
            "bubble": Button(120, 220, 240, 60, "Bubble Sort", self.text_font),
            "selection": Button(380, 220, 240, 60, "Selection Sort", self.text_font),
            "insertion": Button(640, 220, 240, 60, "Insertion Sort", self.text_font),
            "back": Button(380, 420, 240, 55, "Back", self.text_font),
        }

        self.buttons = {
            "step": Button(720, 170, 190, 50, "Step", self.text_font),
            "auto": Button(720, 240, 190, 50, "Auto Sort", self.text_font),
            "reset": Button(720, 310, 190, 50, "Reset", self.text_font),
            "back": Button(720, 380, 190, 50, "Back", self.text_font),
        }

        self.animation_type = None
        self.animation_progress = 0

        self.before_values = []
        self.after_values = []
        self.compare_indices = None
        self.swapped = False

        self.auto_sort = False
        self.message = "Choose a sorting algorithm."

        self.reset()

    def reset(self):
        self.selected_algorithm = None
        self.reset_sorting_state()

    def reset_sorting_state(self):
        self.sorting_array.reset()

        self.animation_type = None
        self.animation_progress = 0

        self.before_values = []
        self.after_values = []
        self.compare_indices = None
        self.swapped = False

        self.auto_sort = False

        if self.selected_algorithm is None:
            self.message = "Choose a sorting algorithm."
        else:
            algorithm_name = self.algorithm_info[self.selected_algorithm]["name"]
            self.message = f"Click Step or Auto Sort to start {algorithm_name}."

    def select_algorithm(self, algorithm):
        self.selected_algorithm = algorithm
        self.sorting_array.set_algorithm(algorithm)
        self.reset_sorting_state()

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.selected_algorithm is None:
                    self.app.change_page("menu")
                else:
                    self.selected_algorithm = None
                    self.auto_sort = False
                    self.animation_type = None

        if self.selected_algorithm is None:
            self.handle_algorithm_selection_event(event)
            return

        if self.animation_type is not None:
            return

        if self.buttons["step"].is_clicked(event):
            self.auto_sort = False
            self.start_sort_step()

        elif self.buttons["auto"].is_clicked(event):
            self.auto_sort = not self.auto_sort

            if self.auto_sort:
                self.message = "Auto sorting..."
                self.start_sort_step()
            else:
                self.message = "Auto sort paused."

        elif self.buttons["reset"].is_clicked(event):
            self.reset_sorting_state()

        elif self.buttons["back"].is_clicked(event):
            self.selected_algorithm = None
            self.auto_sort = False
            self.animation_type = None
            self.message = "Choose a sorting algorithm."

    def handle_algorithm_selection_event(self, event):
        if self.algorithm_buttons["bubble"].is_clicked(event):
            self.select_algorithm("bubble")

        elif self.algorithm_buttons["selection"].is_clicked(event):
            self.select_algorithm("selection")

        elif self.algorithm_buttons["insertion"].is_clicked(event):
            self.select_algorithm("insertion")

        elif self.algorithm_buttons["back"].is_clicked(event):
            self.app.change_page("menu")

    def update(self):
        if self.selected_algorithm is None:
            return

        if self.animation_type is not None:
            self.animation_progress += 0.05

            if self.animation_progress >= 1:
                self.animation_type = None
                self.animation_progress = 0

                if self.sorting_array.is_sorted():
                    self.auto_sort = False
                    self.message = "Array is sorted."
                elif self.auto_sort:
                    self.start_sort_step()

        elif self.auto_sort:
            self.start_sort_step()

    def draw(self, screen):
        screen.fill(DARK_BG)

        if self.selected_algorithm is None:
            self.draw_algorithm_selection(screen)
        else:
            self.draw_title(screen)
            self.draw_sorting_area(screen)
            self.draw_buttons(screen)
            self.draw_explanation(screen)

    def draw_algorithm_selection(self, screen):
        title = self.title_font.render("Sorting Visualizer", True, YELLOW)
        title_rect = title.get_rect(center=(500, 90))
        screen.blit(title, title_rect)

        subtitle = self.text_font.render(
            "Choose a sorting algorithm",
            True,
            WHITE
        )
        subtitle_rect = subtitle.get_rect(center=(500, 145))
        screen.blit(subtitle, subtitle_rect)

        for button in self.algorithm_buttons.values():
            button.draw(screen)

        lines = [
            "Bubble Sort: compare adjacent values and swap them.",
            "Selection Sort: find the minimum value and move it to the front.",
            "Insertion Sort: insert each value into the sorted part."
        ]

        x = 120
        y = 320
        line_height = 28

        for line in lines:
            line_surface = self.small_font.render(line, True, WHITE)
            screen.blit(line_surface, (x, y))
            y += line_height

        hint = self.small_font.render("Press ESC to return to menu", True, GRAY)
        screen.blit(hint, (40, 600))

    def draw_title(self, screen):
        algorithm_name = self.algorithm_info[self.selected_algorithm]["name"]
        description = self.algorithm_info[self.selected_algorithm]["description"]

        title = self.title_font.render(algorithm_name, True, YELLOW)
        screen.blit(title, (40, 30))

        subtitle = self.small_font.render(description, True, WHITE)
        screen.blit(subtitle, (40, 85))

        hint = self.small_font.render("Press ESC to choose another sorting algorithm", True, GRAY)
        screen.blit(hint, (40, 115))

    def draw_sorting_area(self, screen):
        panel_rect = pygame.Rect(50, 170, 630, 340)
        pygame.draw.rect(screen, PANEL, panel_rect, border_radius=16)

        if self.animation_type is None:
            values = self.sorting_array.get_values()
            self.draw_bars(screen, panel_rect, values)
        else:
            self.draw_animated_bars(screen, panel_rect)

        message_surface = self.small_font.render(self.message, True, YELLOW)
        message_rect = message_surface.get_rect(center=(panel_rect.centerx, panel_rect.bottom - 25))
        screen.blit(message_surface, message_rect)

    def draw_bars(self, screen, panel_rect, values):
        x_positions, bar_width, base_y, max_bar_height = self.calculate_bar_layout(panel_rect, values)

        sorted_state = self.sorting_array.is_sorted()

        for index, value in enumerate(values):
            color = GREEN if sorted_state else BLUE

            self.draw_bar(
                screen,
                x_positions[index],
                base_y,
                bar_width,
                max_bar_height,
                value,
                color
            )

    def draw_animated_bars(self, screen, panel_rect):
        values = self.before_values
        x_positions, bar_width, base_y, max_bar_height = self.calculate_bar_layout(panel_rect, values)

        left_index, right_index = self.compare_indices

        for index, value in enumerate(values):
            if self.swapped and index in (left_index, right_index):
                continue

            if index in (left_index, right_index):
                color = YELLOW
            else:
                color = BLUE

            self.draw_bar(
                screen,
                x_positions[index],
                base_y,
                bar_width,
                max_bar_height,
                value,
                color
            )

        if self.swapped:
            left_value = values[left_index]
            right_value = values[right_index]

            left_start_x = x_positions[left_index]
            right_start_x = x_positions[right_index]

            left_current_x = left_start_x + (right_start_x - left_start_x) * self.animation_progress
            right_current_x = right_start_x + (left_start_x - right_start_x) * self.animation_progress

            self.draw_bar(
                screen,
                left_current_x,
                base_y,
                bar_width,
                max_bar_height,
                left_value,
                YELLOW
            )

            self.draw_bar(
                screen,
                right_current_x,
                base_y,
                bar_width,
                max_bar_height,
                right_value,
                YELLOW
            )

    def calculate_bar_layout(self, panel_rect, values):
        bar_count = len(values)
        bar_width = 50

        left_padding = 50
        right_padding = 50

        usable_width = panel_rect.width - left_padding - right_padding

        if bar_count <= 1:
            gap = 0
        else:
            gap = (usable_width - bar_count * bar_width) // (bar_count - 1)

        start_x = panel_rect.x + left_padding
        x_positions = []

        for index in range(bar_count):
            x = start_x + index * (bar_width + gap)
            x_positions.append(x)

        base_y = panel_rect.bottom - 70
        max_bar_height = 210

        return x_positions, bar_width, base_y, max_bar_height

    def draw_bar(self, screen, x, base_y, width, max_height, value, color):
        max_value = 100
        height = int((value / max_value) * max_height)

        y = base_y - height

        rect = pygame.Rect(int(x), y, width, height)
        pygame.draw.rect(screen, color, rect, border_radius=8)
        pygame.draw.rect(screen, WHITE, rect, 2, border_radius=8)

        value_text = self.small_font.render(str(value), True, WHITE)
        value_rect = value_text.get_rect(center=(int(x) + width // 2, y - 18))
        screen.blit(value_text, value_rect)

    def draw_buttons(self, screen):
        for button in self.buttons.values():
            button.draw(screen)

    def draw_explanation(self, screen):
        algorithm_name = self.algorithm_info[self.selected_algorithm]["name"]

        title = "Operation explanation:"

        if self.selected_algorithm == "bubble":
            lines = [
                "Step: compare one adjacent pair and swap if needed.",
                "Auto Sort: repeatedly performs Bubble Sort steps.",
                "Reset: restore the original unsorted array.",
                "Back: return to the sorting algorithm selection page."
            ]

        elif self.selected_algorithm == "selection":
            lines = [
                "Step: compare values to find the minimum value.",
                "After one scan, the minimum value is moved to the front.",
                "Auto Sort: repeatedly performs Selection Sort steps.",
                "Back: return to the sorting algorithm selection page."
            ]

        else:
            lines = [
                "Step: compare nearby values and move smaller values left.",
                "The left side gradually becomes sorted.",
                "Auto Sort: repeatedly performs Insertion Sort steps.",
                "Back: return to the sorting algorithm selection page."
            ]

        x = 80
        y = 530
        max_width = 850
        line_height = 21

        title_surface = self.small_font.render(title, True, YELLOW)
        screen.blit(title_surface, (x, y))
        y += 25

        for line in lines:
            y = self.draw_wrapped_text(
                screen,
                line,
                x,
                y,
                max_width,
                self.small_font,
                WHITE,
                line_height
            )
            y += 2

    def draw_wrapped_text(self, screen, text, x, y, max_width, font, color, line_height):
        words = text.split(" ")
        current_line = ""

        for word in words:
            test_line = current_line + word + " "
            test_width = font.size(test_line)[0]

            if test_width <= max_width:
                current_line = test_line
            else:
                line_surface = font.render(current_line, True, color)
                screen.blit(line_surface, (x, y))
                y += line_height
                current_line = word + " "

        if current_line:
            line_surface = font.render(current_line, True, color)
            screen.blit(line_surface, (x, y))
            y += line_height

        return y

    def start_sort_step(self):
        result = self.sorting_array.sort_step()

        if result["done"]:
            self.auto_sort = False
            self.message = "Array is already sorted."
            return

        self.before_values = result["before"]
        self.after_values = result["after"]
        self.compare_indices = result["indices"]
        self.swapped = result["swapped"]

        self.animation_type = "swap" if self.swapped else "compare"
        self.animation_progress = 0

        self.message = result["message"]