import pygame

from settings import SCREEN_WIDTH, WHITE, DARK_BG, YELLOW, GRAY
from ui.button import Button
from structures.binary_search import BinarySearch


GREEN = (80, 200, 120)
BLUE = (80, 160, 220)
BLACK = (0, 0, 0)

LEFT_COLOR = (100, 200, 255)
MID_COLOR = (255, 220, 80)
RIGHT_COLOR = (255, 130, 130)


class BinarySearchPage:
    def __init__(self, app):
        self.app = app

        self.title_font = pygame.font.SysFont("arial", 46, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

        self.data = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72]
        self.target = 23

        self.binary_search = BinarySearch(self.data)
        self.steps = None
        self.current_step = None
        self.finished = False

        self.next_button = Button(180, 520, 220, 55, "Next Step", self.text_font)
        self.reset_button = Button(430, 520, 220, 55, "Reset", self.text_font)
        self.back_button = Button(680, 520, 180, 55, "Back", self.text_font)

        self.reset()

    def reset(self):
        self.steps = self.binary_search.search_steps(self.target)
        self.finished = False

        initial_left = 0
        initial_right = len(self.data) - 1
        initial_mid = (initial_left + initial_right) // 2

        self.current_step = {
            "left": initial_left,
            "right": initial_right,
            "mid": initial_mid,
            "found": None,
            "message": "Initial state: Left, Mid, and Right pointers are shown."
        }

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.app.change_page("menu")

        if self.next_button.is_clicked(event):
            self.next_step()

        if self.reset_button.is_clicked(event):
            self.reset()

        if self.back_button.is_clicked(event):
            self.app.change_page("menu")

    def next_step(self):
        if self.steps is None:
            self.reset()

        if self.finished:
            return

        try:
            self.current_step = next(self.steps)
        except StopIteration:
            self.finished = True

    def update(self):
        pass

    def draw(self, screen):
        screen.fill(DARK_BG)

        title = self.title_font.render("Binary Search", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 60))
        screen.blit(title, title_rect)

        subtitle = self.text_font.render(f"Target: {self.target}", True, WHITE)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 110))
        screen.blit(subtitle, subtitle_rect)

        self.draw_array(screen)
        self.draw_pointers(screen)
        self.draw_message(screen)

        self.next_button.draw(screen)
        self.reset_button.draw(screen)
        self.back_button.draw(screen)

        hint = self.small_font.render(
            "Press ESC or click Back to return to menu",
            True,
            GRAY
        )
        screen.blit(hint, (40, 600))

    def get_array_layout(self):
        box_size = 60
        gap = 12
        total_width = len(self.data) * box_size + (len(self.data) - 1) * gap
        start_x = (SCREEN_WIDTH - total_width) // 2
        y = 230

        return box_size, gap, start_x, y

    def draw_array(self, screen):
        box_size, gap, start_x, y = self.get_array_layout()

        left = None
        right = None
        mid = None
        found = None

        if self.current_step is not None:
            left = self.current_step["left"]
            right = self.current_step["right"]
            mid = self.current_step["mid"]
            found = self.current_step["found"]

        for i, value in enumerate(self.data):
            x = start_x + i * (box_size + gap)

            color = WHITE

            if left is not None and right is not None:
                if i < left or i > right:
                    color = GRAY

            if i == mid:
                color = YELLOW

            if i == found:
                color = GREEN

            pygame.draw.rect(
                screen,
                color,
                (x, y, box_size, box_size),
                border_radius=8
            )

            pygame.draw.rect(
                screen,
                BLACK,
                (x, y, box_size, box_size),
                2,
                border_radius=8
            )

            value_text = self.text_font.render(str(value), True, BLACK)
            value_rect = value_text.get_rect(
                center=(x + box_size // 2, y + box_size // 2)
            )
            screen.blit(value_text, value_rect)

            index_text = self.small_font.render(str(i), True, WHITE)
            index_rect = index_text.get_rect(
                center=(x + box_size // 2, y + box_size + 22)
            )
            screen.blit(index_text, index_rect)

        index_label = self.small_font.render("Index", True, GRAY)
        screen.blit(index_label, (start_x - 65, y + box_size + 10))

    def draw_pointer(self, screen, x, box_y, label, color, level=0):
        tip_y = box_y - 8
        top_y = box_y - 75 - level * 28

        label_text = self.small_font.render(label, True, color)
        label_rect = label_text.get_rect(center=(x, top_y - 18))
        screen.blit(label_text, label_rect)

        pygame.draw.line(
            screen,
            color,
            (x, top_y),
            (x, tip_y - 10),
            4
        )

        pygame.draw.polygon(
            screen,
            color,
            [
                (x, tip_y),
                (x - 7, tip_y - 12),
                (x + 7, tip_y - 12)
            ]
        )

    def draw_pointers(self, screen):
        if self.current_step is None:
            return

        left = self.current_step["left"]
        right = self.current_step["right"]
        mid = self.current_step["mid"]

        if left is None or right is None or mid is None:
            return

        box_size, gap, start_x, y = self.get_array_layout()

        pointer_map = {}

        pointer_map.setdefault(left, []).append(("Left", LEFT_COLOR))
        pointer_map.setdefault(mid, []).append(("Mid", MID_COLOR))
        pointer_map.setdefault(right, []).append(("Right", RIGHT_COLOR))

        for index, pointer_list in pointer_map.items():
            center_x = start_x + index * (box_size + gap) + box_size // 2

            if len(pointer_list) == 1:
                offsets = [0]
            elif len(pointer_list) == 2:
                offsets = [-16, 16]
            else:
                offsets = [-22, 0, 22]

            for level, ((label, color), dx) in enumerate(zip(pointer_list, offsets)):
                self.draw_pointer(
                    screen,
                    center_x + dx,
                    y,
                    label,
                    color,
                    level=level
                )

    def draw_message(self, screen):
        if self.current_step is None:
            message = "Click Next Step to start binary search."
        else:
            message = self.current_step["message"]

        message_text = self.small_font.render(message, True, WHITE)
        message_rect = message_text.get_rect(center=(SCREEN_WIDTH // 2, 390))
        screen.blit(message_text, message_rect)

        if self.current_step is not None:
            left = self.current_step["left"]
            right = self.current_step["right"]
            mid = self.current_step["mid"]

            if left is not None and right is not None and mid is not None:
                pointer_text = self.small_font.render(
                    f"Current pointers: left = {left}, mid = {mid}, right = {right}",
                    True,
                    BLUE
                )
                pointer_rect = pointer_text.get_rect(center=(SCREEN_WIDTH // 2, 430))
                screen.blit(pointer_text, pointer_rect)