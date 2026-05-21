# pages/menu_page.py

import pygame

from settings import SCREEN_WIDTH, WHITE, DARK_BG, YELLOW, GRAY
from ui.button import Button


class MenuPage:
    def __init__(self, app):
        self.app = app

        self.title_font = pygame.font.SysFont("arial", 54, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

        self.buttons = [
            ("stack", Button(180, 220, 280, 60, "Stack", self.text_font)),
            ("queue", Button(540, 220, 280, 60, "Queue", self.text_font)),

            ("linked_list", Button(180, 310, 280, 60, "Linked List", self.text_font)),
            ("binary_tree", Button(540, 310, 280, 60, "Binary Tree", self.text_font)),

            ("sorting", Button(180, 400, 280, 60, "Sorting", self.text_font)),
            ("graph", Button(540, 400, 280, 60, "Graph", self.text_font)),

            ("binary_search", Button(360, 460, 280, 60, "Binary Search", self.text_font)),
        ]

    def reset(self):
        pass

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.app.stop()

        for page_name, button in self.buttons:
            if button.is_clicked(event):
                if page_name is not None:
                    self.app.change_page(page_name)

    def update(self):
        pass

    def draw(self, screen):
        screen.fill(DARK_BG)

        title = self.title_font.render("Data Structure Visualizer", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 80))
        screen.blit(title, title_rect)

        subtitle = self.text_font.render(
            "Click a data structure to see its animation",
            True,
            WHITE
        )
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 125))
        screen.blit(subtitle, subtitle_rect)

        for page_name, button in self.buttons:
            button.draw(screen)

        hint = self.small_font.render("Press ESC to quit", True, GRAY)
        screen.blit(hint, (40, 600))