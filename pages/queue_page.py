# pages/queue_page.py

import pygame

from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    WHITE, BLACK, DARK_BG, PANEL,
    BLUE, GREEN, YELLOW, RED, GRAY
)
from ui.button import Button
from structures.queue import Queue


class QueuePage:
    def __init__(self, app):
        self.app = app

        self.title_font = pygame.font.SysFont("arial", 46, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

        self.queue = Queue(max_size=5)

        self.buttons = {
            "enqueue": Button(720, 190, 180, 50, "Enqueue", self.text_font),
            "dequeue": Button(720, 260, 180, 50, "Dequeue", self.text_font),
            "reset": Button(720, 330, 180, 50, "Reset", self.text_font),
            "back": Button(720, 400, 180, 50, "Back", self.text_font),
        }

        self.animation_type = None
        self.animation_value = None
        self.animation_progress = 0

        self.next_value = 1

        self.reset()

    def reset(self):
        self.queue.clear()
        self.queue.enqueue(1)
        self.queue.enqueue(2)
        self.queue.enqueue(3)

        self.next_value = 4

        self.animation_type = None
        self.animation_value = None
        self.animation_progress = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.app.change_page("menu")

        if self.animation_type is not None:
            return

        if self.buttons["enqueue"].is_clicked(event):
            self.start_enqueue_animation()

        elif self.buttons["dequeue"].is_clicked(event):
            self.start_dequeue_animation()

        elif self.buttons["reset"].is_clicked(event):
            self.reset()

        elif self.buttons["back"].is_clicked(event):
            self.app.change_page("menu")

    def update(self):
        if self.animation_type is None:
            return

        self.animation_progress += 0.04

        if self.animation_progress >= 1:
            if self.animation_type == "enqueue":
                self.queue.enqueue(self.animation_value)
                self.next_value += 1

            elif self.animation_type == "dequeue":
                self.queue.dequeue()

            self.animation_type = None
            self.animation_value = None
            self.animation_progress = 0

    def draw(self, screen):
        screen.fill(DARK_BG)

        self.draw_title(screen)
        self.draw_queue_area(screen)
        self.draw_buttons(screen)
        self.draw_explanation(screen)

    def draw_title(self, screen):
        title = self.title_font.render("Queue Visualizer", True, YELLOW)
        screen.blit(title, (40, 30))

        subtitle = self.small_font.render(
            "Queue follows FIFO: First In, First Out",
            True,
            WHITE
        )
        screen.blit(subtitle, (40, 85))

        hint = self.small_font.render("Press ESC to return to menu", True, GRAY)
        screen.blit(hint, (40, 115))

    def draw_queue_area(self, screen):
        panel_rect = pygame.Rect(80, 230, 580, 220)
        pygame.draw.rect(screen, PANEL, panel_rect, border_radius=16)

        start_x = 130
        y = 315
        block_width = 80
        block_height = 55
        gap = 95

        items = self.queue.get_items()

        if self.animation_type == "dequeue":
            visible_items = items[1:]
            start_index = 1
        else:
            visible_items = items
            start_index = 0

        for index, value in enumerate(visible_items):
            real_index = index + start_index
            x = start_x + real_index * gap

            if real_index == 0:
                color = GREEN
            elif real_index == len(items) - 1:
                color = RED
            else:
                color = BLUE

            self.draw_block(screen, x, y, block_width, block_height, value, color)

        if self.animation_type == "enqueue":
            target_x = start_x + len(items) * gap
            start_move_x = 620
            current_x = start_move_x + (target_x - start_move_x) * self.animation_progress

            self.draw_block(
                screen,
                current_x,
                y,
                block_width,
                block_height,
                self.animation_value,
                YELLOW
            )

        elif self.animation_type == "dequeue":
            source_x = start_x
            target_x = 20
            current_x = source_x + (target_x - source_x) * self.animation_progress

            self.draw_block(
                screen,
                current_x,
                y,
                block_width,
                block_height,
                self.animation_value,
                RED
            )

        front_label = self.small_font.render("Front", True, GREEN)
        rear_label = self.small_font.render("Rear", True, RED)

        screen.blit(front_label, (120, 390))
        screen.blit(rear_label, (570, 390))

        arrow_text = self.small_font.render("Dequeue  ←        Queue items        ←  Enqueue", True, YELLOW)
        screen.blit(arrow_text, (130, 470))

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
            "Enqueue: add a new item to the rear of the queue.",
            "Dequeue: remove the item from the front of the queue.",
            "Queue is useful when items must be processed in arrival order."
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

    def start_enqueue_animation(self):
        if self.queue.is_full():
            return

        self.animation_type = "enqueue"
        self.animation_value = self.next_value
        self.animation_progress = 0

    def start_dequeue_animation(self):
        if self.queue.is_empty():
            return

        self.animation_type = "dequeue"
        self.animation_value = self.queue.peek_front()
        self.animation_progress = 0