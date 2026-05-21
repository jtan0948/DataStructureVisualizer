# ui/button.py

import pygame

from settings import WHITE, BLUE, LIGHT_BLUE, GRAY


class Button:
    def __init__(self, x, y, width, height, text, font, enabled=True):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.enabled = enabled

    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()

        if not self.enabled:
            color = GRAY
        elif self.rect.collidepoint(mouse_pos):
            color = LIGHT_BLUE
        else:
            color = BLUE

        pygame.draw.rect(screen, color, self.rect, border_radius=12)
        pygame.draw.rect(screen, WHITE, self.rect, 2, border_radius=12)

        text_surface = self.font.render(self.text, True, WHITE)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def is_clicked(self, event):
        if not self.enabled:
            return False

        return (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        )