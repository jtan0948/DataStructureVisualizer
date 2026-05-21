# pages/linked_list_page.py

import pygame

from settings import (
    WHITE, BLACK, DARK_BG, PANEL,
    BLUE, GREEN, YELLOW, RED, GRAY
)
from ui.button import Button
from structures.linked_list import LinkedList


class LinkedListPage:
    def __init__(self, app):
        self.app = app

        self.title_font = pygame.font.SysFont("arial", 46, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

        self.linked_list = LinkedList(max_size=5)

        self.buttons = {
            "append": Button(720, 170, 190, 50, "Append", self.text_font),
            "remove": Button(720, 240, 190, 50, "Remove Head", self.text_font),
            "traverse": Button(720, 310, 190, 50, "Traverse", self.text_font),
            "reset": Button(720, 380, 190, 50, "Reset", self.text_font),
            "back": Button(720, 450, 190, 50, "Back", self.text_font),
        }

        self.animation_type = None
        self.animation_value = None
        self.animation_progress = 0

        self.next_value = 40

        self.reset()

    def reset(self):
        self.linked_list.clear()

        self.linked_list.append(10)
        self.linked_list.append(20)
        self.linked_list.append(30)

        self.next_value = 40

        self.animation_type = None
        self.animation_value = None
        self.animation_progress = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.app.change_page("menu")

        if self.animation_type is not None:
            return

        if self.buttons["append"].is_clicked(event):
            self.start_append_animation()

        elif self.buttons["remove"].is_clicked(event):
            self.start_remove_animation()

        elif self.buttons["traverse"].is_clicked(event):
            self.start_traverse_animation()

        elif self.buttons["reset"].is_clicked(event):
            self.reset()

        elif self.buttons["back"].is_clicked(event):
            self.app.change_page("menu")

    def update(self):
        if self.animation_type is None:
            return

        self.animation_progress += 0.035

        if self.animation_progress >= 1:
            if self.animation_type == "append":
                self.linked_list.append(self.animation_value)
                self.next_value += 10

            elif self.animation_type == "remove":
                self.linked_list.remove_head()

            self.animation_type = None
            self.animation_value = None
            self.animation_progress = 0

    def draw(self, screen):
        screen.fill(DARK_BG)

        self.draw_title(screen)
        self.draw_linked_list_area(screen)
        self.draw_buttons(screen)
        self.draw_explanation(screen)

    def draw_title(self, screen):
        title = self.title_font.render("Linked List Visualizer", True, YELLOW)
        screen.blit(title, (40, 30))

        subtitle = self.small_font.render(
            "Linked List stores nodes connected by next references.",
            True,
            WHITE
        )
        screen.blit(subtitle, (40, 85))

        hint = self.small_font.render("Press ESC to return to menu", True, GRAY)
        screen.blit(hint, (40, 115))

    def draw_linked_list_area(self, screen):
        panel_rect = pygame.Rect(50, 250, 630, 210)
        pygame.draw.rect(screen, PANEL, panel_rect, border_radius=16)

        values = self.linked_list.get_values()

        node_width = 80
        node_height = 60

        left_padding = 30
        right_padding = 30
        none_space = 70
        min_arrow_space = 12
        max_arrow_space = 35

        # Decide how many nodes the layout needs to reserve space for.
        # During append animation, reserve one extra position for the new node.
        if self.animation_type == "append":
            layout_count = len(values) + 1
        else:
            layout_count = max(1, len(values))

        usable_width = panel_rect.width - left_padding - right_padding

        # Dynamically calculate arrow space so that all nodes and None fit inside the panel.
        if layout_count <= 1:
            arrow_space = 0
        else:
            arrow_space = (
                usable_width
                - none_space
                - layout_count * node_width
            ) // (layout_count - 1)

            arrow_space = max(
                min_arrow_space,
                min(max_arrow_space, arrow_space)
            )

        content_width = (
            layout_count * node_width
            + max(0, layout_count - 1) * arrow_space
            + none_space
        )

        start_x = panel_rect.x + left_padding + max(
            0,
            (usable_width - content_width) // 2
        )

        y = panel_rect.y + 65

        active_index = None
        if self.animation_type == "traverse" and len(values) > 0:
            active_index = min(
                int(self.animation_progress * len(values)),
                len(values) - 1
            )

        # Draw current nodes.
        for index, value in enumerate(values):
            # During remove animation, do not draw the head as a normal node.
            # It will be drawn separately as a moving red node.
            if self.animation_type == "remove" and index == 0:
                continue

            x = start_x + index * (node_width + arrow_space)

            if index == active_index:
                color = YELLOW
            elif index == 0:
                color = GREEN
            else:
                color = BLUE

            self.draw_node(screen, x, y, node_width, node_height, value, color)

            # Draw arrow to next visible node.
            if index < len(values) - 1:
                next_x = start_x + (index + 1) * (node_width + arrow_space)

                # If removing the head, do not draw arrow from the removed node.
                if not (self.animation_type == "remove" and index == 0):
                    self.draw_arrow(
                        screen,
                        x + node_width,
                        y + node_height // 2,
                        next_x - 10,
                        y + node_height // 2
                    )

        # Draw append animation.
        if self.animation_type == "append":
            target_x = start_x + len(values) * (node_width + arrow_space)
            start_y = 180
            target_y = y
            current_y = start_y + (target_y - start_y) * self.animation_progress

            self.draw_node(
                screen,
                target_x,
                current_y,
                node_width,
                node_height,
                self.animation_value,
                YELLOW
            )

        # Draw remove head animation.
        elif self.animation_type == "remove":
            source_x = start_x
            target_x = -100
            current_x = source_x + (target_x - source_x) * self.animation_progress

            self.draw_node(
                screen,
                current_x,
                y,
                node_width,
                node_height,
                self.animation_value,
                RED
            )

        # Draw Head label.
        if len(values) > 0:
            if self.animation_type == "remove" and len(values) > 1:
                head_index = 1
            else:
                head_index = 0

            head_x = start_x + head_index * (node_width + arrow_space)
            head_text = self.small_font.render("Head", True, GREEN)
            screen.blit(head_text, (head_x, y + 80))

        # Draw None label and keep it inside the panel.
        if self.animation_type == "append":
            none_index = len(values) + 1
        else:
            none_index = len(values)

        last_right = (
            start_x
            + max(0, none_index - 1) * (node_width + arrow_space)
            + node_width
        )

        none_surface = self.small_font.render("None", True, RED)
        none_width = none_surface.get_width()

        none_x = min(
            last_right + 15,
            panel_rect.right - right_padding - none_width
        )

        screen.blit(none_surface, (none_x, y + 15))

        label = self.small_font.render(
            "Each node stores data and a next reference.",
            True,
            YELLOW
        )
        screen.blit(label, (120, 480))

    def draw_node(self, screen, x, y, width, height, value, color):
        rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(screen, color, rect, border_radius=10)
        pygame.draw.rect(screen, WHITE, rect, 2, border_radius=10)

        text_color = BLACK if color == YELLOW else WHITE
        text = self.text_font.render(str(value), True, text_color)
        text_rect = text.get_rect(center=rect.center)
        screen.blit(text, text_rect)

    def draw_arrow(self, screen, start_x, start_y, end_x, end_y):
        pygame.draw.line(screen, WHITE, (start_x, start_y), (end_x, end_y), 2)

        pygame.draw.polygon(
            screen,
            WHITE,
            [
                (end_x, end_y),
                (end_x - 8, end_y - 5),
                (end_x - 8, end_y + 5),
            ]
        )

    def draw_buttons(self, screen):
        for button in self.buttons.values():
            button.draw(screen)

    def draw_explanation(self, screen):
        title = "Operation explanation:"

        lines = [
            "Append: add a new node to the end of the linked list.",
            "Remove Head: remove the first node from the list.",
            "Traverse: visit each node by following the next reference."
        ]

        x = 80
        y = 525
        max_width = 590
        line_height = 25

        title_surface = self.small_font.render(title, True, YELLOW)
        screen.blit(title_surface, (x, y))
        y += 32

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
            y += 6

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

    def start_append_animation(self):
        if self.linked_list.is_full():
            return

        self.animation_type = "append"
        self.animation_value = self.next_value
        self.animation_progress = 0

    def start_remove_animation(self):
        if self.linked_list.is_empty():
            return

        values = self.linked_list.get_values()

        self.animation_type = "remove"
        self.animation_value = values[0]
        self.animation_progress = 0

    def start_traverse_animation(self):
        if self.linked_list.is_empty():
            return

        self.animation_type = "traverse"
        self.animation_value = None
        self.animation_progress = 0
