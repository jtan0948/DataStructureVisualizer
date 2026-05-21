# pages/stack_page.py

import pygame

from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    WHITE, BLACK, DARK_BG, PANEL,
    BLUE, GREEN, YELLOW, RED, GRAY
)
from ui.button import Button
from structures.stack import Stack


class StackPage:
    def __init__(self, app):
        self.app = app

        self.title_font = pygame.font.SysFont("arial", 46, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

        self.stack = Stack(max_size=5)

        self.buttons = {
            "push": Button(720, 190, 180, 50, "Push", self.text_font),
            "pop": Button(720, 260, 180, 50, "Pop", self.text_font),
            "reset": Button(720, 330, 180, 50, "Reset", self.text_font),
            "back": Button(720, 400, 180, 50, "Back", self.text_font),
        }

        self.animation_type = None
        self.animation_value = None
        self.animation_progress = 0

        self.next_value = 10

        self.reset()

    def reset(self):
        self.stack.clear()
        self.stack.push(10)
        self.stack.push(20)

        self.next_value = 30

        self.animation_type = None
        self.animation_value = None
        self.animation_progress = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.app.change_page("menu")

        if self.animation_type is not None:
            return

        if self.buttons["push"].is_clicked(event):
            self.start_push_animation()

        elif self.buttons["pop"].is_clicked(event):
            self.start_pop_animation()

        elif self.buttons["reset"].is_clicked(event):
            self.reset()

        elif self.buttons["back"].is_clicked(event):
            self.app.change_page("menu")

    def update(self):
        if self.animation_type is None:
            return

        self.animation_progress += 0.04

        if self.animation_progress >= 1:
            if self.animation_type == "push":
                self.stack.push(self.animation_value)
                self.next_value += 10

            elif self.animation_type == "pop":
                self.stack.pop()

            self.animation_type = None
            self.animation_value = None
            self.animation_progress = 0

    def draw(self, screen):
        screen.fill(DARK_BG)

        self.draw_title(screen)
        self.draw_stack_area(screen)
        self.draw_buttons(screen)
        self.draw_explanation(screen)

    def draw_title(self, screen):
        title = self.title_font.render("Stack Visualizer", True, YELLOW)
        screen.blit(title, (40, 30))

        subtitle = self.small_font.render(
            "Stack follows LIFO: Last In, First Out",
            True,
            WHITE
        )
        screen.blit(subtitle, (40, 85))

        hint = self.small_font.render("Press ESC to return to menu", True, GRAY)
        screen.blit(hint, (40, 115))

    def draw_stack_area(self, screen):
        panel_rect = pygame.Rect(280, 170, 300, 390)
        pygame.draw.rect(screen, PANEL, panel_rect, border_radius=16)

        base_x = 370
        base_y = 490
        block_width = 120
        block_height = 48
        gap = 58

        items = self.stack.get_items()

        if self.animation_type == "pop":
            visible_items = items[:-1]
        else:
            visible_items = items

        for index, value in enumerate(visible_items):
            x = base_x
            y = base_y - index * gap

            is_top = index == len(visible_items) - 1
            color = GREEN if is_top else BLUE

            self.draw_block(screen, x, y, block_width, block_height, value, color)

        if self.animation_type == "push":
            target_y = base_y - len(items) * gap
            start_y = 150
            current_y = start_y + (target_y - start_y) * self.animation_progress

            self.draw_block(
                screen,
                base_x,
                current_y,
                block_width,
                block_height,
                self.animation_value,
                YELLOW
            )

        elif self.animation_type == "pop":
            source_y = base_y - (len(items) - 1) * gap
            target_y = 150
            current_y = source_y + (target_y - source_y) * self.animation_progress

            self.draw_block(
                screen,
                base_x,
                current_y,
                block_width,
                block_height,
                self.animation_value,
                RED
            )

        stack_label = self.text_font.render("Top", True, YELLOW)
        screen.blit(stack_label, (500, 185))

    def draw_block(self, screen, x, y, width, height, value, color):
        rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(screen, color, rect, border_radius=10)
        pygame.draw.rect(screen, WHITE, rect, 2, border_radius=10)

        text_color = BLACK if color == YELLOW else WHITE
        text = self.text_font.render(str(value), True, text_color)
        text_rect = text.get_rect(center=rect.center)
        screen.blit(text, text_rect)

    def draw_buttons(self, screen):
        for button in self.buttons.values():
            button.draw(screen)

    def draw_explanation(self, screen):
        title = "Operation explanation:"

        lines = [
        "Push: add a new item to the top of the stack.",
        "Pop: remove the item from the top of the stack.",
        "Only the top item can be accessed directly."
        ]

        x = 660
        y = 500
        max_width = 300
        line_height = 26

        title_surface = self.small_font.render(title, True, YELLOW)
        screen.blit(title_surface, (x, y))
        y += 35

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
            y += 8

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

    def start_push_animation(self):
        if self.stack.is_full():
            return

        self.animation_type = "push"
        self.animation_value = self.next_value
        self.animation_progress = 0

    def start_pop_animation(self):
        if self.stack.is_empty():
            return

        self.animation_type = "pop"
        self.animation_value = self.stack.peek()
        self.animation_progress = 0