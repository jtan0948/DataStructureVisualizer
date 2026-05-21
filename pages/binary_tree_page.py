# pages/binary_tree_page.py

import pygame

from settings import (
    WHITE, BLACK, DARK_BG, PANEL,
    BLUE, GREEN, YELLOW, RED, GRAY
)
from ui.button import Button
from structures.binary_tree import NormalBinarySearchTree, AVLTree, RedBlackTree


class BinaryTreePage:
    def __init__(self, app):
        self.app = app

        self.title_font = pygame.font.SysFont("arial", 46, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

        self.selected_tree_type = None
        self.current_tree = None

        self.tree_info = {
            "normal": {
                "name": "Normal Binary Tree",
                "description": "This version inserts like a normal BST and does not rebalance itself."
            },
            "balanced": {
                "name": "Balanced Binary Tree",
                "description": "This version uses AVL-style rotations to keep the height balanced."
            },
            "red_black": {
                "name": "Red-Black Tree",
                "description": "This version shows red-black insertion with recoloring and rotations."
            }
        }

        self.type_buttons = {
            "normal": Button(120, 220, 240, 60, "Normal Tree", self.text_font),
            "balanced": Button(380, 220, 240, 60, "Balanced Tree", self.text_font),
            "red_black": Button(640, 220, 240, 60, "Red-Black Tree", self.text_font),
            "back": Button(380, 420, 240, 55, "Back", self.text_font),
        }

        self.buttons = {
            "insert": Button(720, 180, 190, 50, "Insert", self.text_font),
            "preorder": Button(720, 250, 190, 50, "Preorder", self.text_font),
            "reset": Button(720, 320, 190, 50, "Reset", self.text_font),
            "back": Button(720, 390, 190, 50, "Back", self.text_font),
        }

        self.animation_type = None
        self.animation_progress = 0

        self.traversal_order = []

        self.rb_snapshots = []
        self.rb_snapshot_index = 0

        self.next_insert_values = []
        self.next_insert_index = 0

        self.message = "Choose a tree type."

    def reset(self):
        self.selected_tree_type = None
        self.current_tree = None
        self.animation_type = None
        self.animation_progress = 0
        self.traversal_order = []
        self.rb_snapshots = []
        self.rb_snapshot_index = 0
        self.message = "Choose a tree type."

    def select_tree_type(self, tree_type):
        self.selected_tree_type = tree_type
        self.reset_current_tree()

    def reset_current_tree(self):
        self.animation_type = None
        self.animation_progress = 0
        self.traversal_order = []
        self.rb_snapshots = []
        self.rb_snapshot_index = 0
        self.next_insert_index = 0

        if self.selected_tree_type == "normal":
            self.current_tree = NormalBinarySearchTree([50, 40, 30, 20, 10, 60])
            self.next_insert_values = [5, 1, 0]
            self.message = "Normal tree: insertion does not rebalance the tree."

        elif self.selected_tree_type == "balanced":
            self.current_tree = AVLTree([50, 40, 30, 20, 10, 60])
            self.next_insert_values = [5, 1, 0]
            self.message = "Balanced tree: AVL rotations keep the height smaller."

        elif self.selected_tree_type == "red_black":
            self.current_tree = RedBlackTree([40, 20, 60, 10, 30, 50, 70])
            self.next_insert_values = [5, 1, 0, 55]
            self.message = "Red-black tree: click Insert to see recoloring and rotations."

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.selected_tree_type is None:
                    self.app.change_page("menu")
                else:
                    self.reset()

        if self.selected_tree_type is None:
            self.handle_type_selection_event(event)
            return

        if self.animation_type is not None:
            return

        if self.buttons["insert"].is_clicked(event):
            self.start_insert()

        elif self.buttons["preorder"].is_clicked(event):
            self.start_preorder_animation()

        elif self.buttons["reset"].is_clicked(event):
            self.reset_current_tree()

        elif self.buttons["back"].is_clicked(event):
            self.reset()

    def handle_type_selection_event(self, event):
        if self.type_buttons["normal"].is_clicked(event):
            self.select_tree_type("normal")

        elif self.type_buttons["balanced"].is_clicked(event):
            self.select_tree_type("balanced")

        elif self.type_buttons["red_black"].is_clicked(event):
            self.select_tree_type("red_black")

        elif self.type_buttons["back"].is_clicked(event):
            self.app.change_page("menu")

    def update(self):
        if self.animation_type is None:
            return

        if self.animation_type == "preorder":
            self.animation_progress += 0.015

            if self.animation_progress >= 1:
                self.animation_type = None
                self.animation_progress = 0
                self.message = "Preorder traversal finished."

        elif self.animation_type == "red_black_insert":
            self.animation_progress += 0.025

            if self.animation_progress >= 1:
                self.animation_progress = 0
                self.rb_snapshot_index += 1

                if self.rb_snapshot_index >= len(self.rb_snapshots):
                    self.animation_type = None
                    self.rb_snapshot_index = len(self.rb_snapshots) - 1
                    self.message = "Red-black insertion finished."
                else:
                    self.message = self.rb_snapshots[self.rb_snapshot_index]["message"]

    def draw(self, screen):
        screen.fill(DARK_BG)

        if self.selected_tree_type is None:
            self.draw_type_selection(screen)
        else:
            self.draw_title(screen)
            self.draw_tree_area(screen)
            self.draw_buttons(screen)
            self.draw_explanation(screen)

    def draw_type_selection(self, screen):
        title = self.title_font.render("Binary Tree Visualizer", True, YELLOW)
        title_rect = title.get_rect(center=(500, 90))
        screen.blit(title, title_rect)

        subtitle = self.text_font.render("Choose a tree type", True, WHITE)
        subtitle_rect = subtitle.get_rect(center=(500, 145))
        screen.blit(subtitle, subtitle_rect)

        for button in self.type_buttons.values():
            button.draw(screen)

        lines = [
            "Normal Tree: follows BST insertion, but it can become unbalanced.",
            "Balanced Tree: uses rotations to keep the tree height smaller.",
            "Red-Black Tree: uses red/black rules to rebalance after insertion."
        ]

        x = 110
        y = 320

        for line in lines:
            line_surface = self.small_font.render(line, True, WHITE)
            screen.blit(line_surface, (x, y))
            y += 30

        hint = self.small_font.render("Press ESC to return to menu", True, GRAY)
        screen.blit(hint, (40, 600))

    def draw_title(self, screen):
        tree_name = self.tree_info[self.selected_tree_type]["name"]
        description = self.tree_info[self.selected_tree_type]["description"]

        title = self.title_font.render(tree_name, True, YELLOW)
        screen.blit(title, (40, 30))

        subtitle = self.small_font.render(description, True, WHITE)
        screen.blit(subtitle, (40, 85))

        hint = self.small_font.render("Press ESC to choose another tree type", True, GRAY)
        screen.blit(hint, (40, 115))

    def draw_tree_area(self, screen):
        panel_rect = pygame.Rect(50, 170, 630, 360)
        pygame.draw.rect(screen, PANEL, panel_rect, border_radius=16)

        root = self.get_display_root()

        if root is None:
            empty_text = self.text_font.render("Tree is empty", True, WHITE)
            empty_rect = empty_text.get_rect(center=panel_rect.center)
            screen.blit(empty_text, empty_rect)
        else:
            positions = self.calculate_tree_positions(root, panel_rect)

            self.draw_edges(screen, root, positions)
            self.draw_nodes(screen, root, positions)

        message_surface = self.small_font.render(self.message, True, YELLOW)
        message_rect = message_surface.get_rect(center=(panel_rect.centerx, panel_rect.bottom - 25))
        screen.blit(message_surface, message_rect)

    def get_display_root(self):
        if self.animation_type == "red_black_insert" and len(self.rb_snapshots) > 0:
            return self.rb_snapshots[self.rb_snapshot_index]["root"]

        if self.current_tree is None:
            return None

        return self.current_tree.get_visual_root()

    def calculate_tree_positions(self, root, panel_rect):
        ordered_nodes = []

        def inorder(node, depth):
            if node is None:
                return

            inorder(node.left, depth + 1)
            ordered_nodes.append((node, depth))
            inorder(node.right, depth + 1)

        inorder(root, 0)

        max_depth = 0

        for node, depth in ordered_nodes:
            if depth > max_depth:
                max_depth = depth

        if max_depth == 0:
            vertical_gap = 80
        else:
            vertical_gap = min(80, (panel_rect.height - 105) / max_depth)

        horizontal_gap = panel_rect.width / (len(ordered_nodes) + 1)

        positions = {}

        for index, item in enumerate(ordered_nodes):
            node, depth = item
            x = panel_rect.left + horizontal_gap * (index + 1)
            y = panel_rect.top + 55 + depth * vertical_gap
            positions[id(node)] = (x, y)

        return positions

    def draw_edges(self, screen, node, positions):
        if node is None:
            return

        x, y = positions[id(node)]

        if node.left is not None:
            child_x, child_y = positions[id(node.left)]
            pygame.draw.line(screen, WHITE, (x, y), (child_x, child_y), 3)
            self.draw_edges(screen, node.left, positions)

        if node.right is not None:
            child_x, child_y = positions[id(node.right)]
            pygame.draw.line(screen, WHITE, (x, y), (child_x, child_y), 3)
            self.draw_edges(screen, node.right, positions)

    def draw_nodes(self, screen, node, positions):
        if node is None:
            return

        x, y = positions[id(node)]

        color = self.get_node_draw_color(node)

        if self.animation_type == "preorder" and len(self.traversal_order) > 0:
            active_index = min(
                int(self.animation_progress * len(self.traversal_order)),
                len(self.traversal_order) - 1
            )

            if node.value == self.traversal_order[active_index]:
                color = YELLOW

        self.draw_node(screen, x, y, node.value, color)

        self.draw_nodes(screen, node.left, positions)
        self.draw_nodes(screen, node.right, positions)

    def get_node_draw_color(self, node):
        if node.color == "green":
            return GREEN

        if node.color == "red":
            return RED

        if node.color == "black":
            return BLACK

        return BLUE

    def draw_node(self, screen, x, y, value, color):
        pygame.draw.circle(screen, color, (int(x), int(y)), 32)
        pygame.draw.circle(screen, WHITE, (int(x), int(y)), 32, 2)

        if color == YELLOW:
            text_color = BLACK
        else:
            text_color = WHITE

        text = self.text_font.render(str(value), True, text_color)
        text_rect = text.get_rect(center=(int(x), int(y)))
        screen.blit(text, text_rect)

    def draw_buttons(self, screen):
        for button in self.buttons.values():
            button.draw(screen)

    def draw_explanation(self, screen):
        title = "Operation explanation:"

        if self.selected_tree_type == "normal":
            lines = [
                "Normal Tree uses ordinary BST insertion.",
                "It does not rotate or rebalance, so one side can become much deeper.",
                "The next inserted values are small, so the left side becomes longer."
            ]

        elif self.selected_tree_type == "balanced":
            lines = [
                "Balanced Tree uses AVL-style balancing.",
                "After insertion, rotations may change the root or subtree structure.",
                "Compared with the normal tree, the height stays smaller."
            ]

        else:
            lines = [
                "Red-Black Tree inserts a new node as red first.",
                "If there is a red-red conflict, it fixes the tree by recoloring or rotating.",
                "Black nodes and red nodes are shown with their actual colors."
            ]

        x = 80
        y = 535
        max_width = 850
        line_height = 22

        title_surface = self.small_font.render(title, True, YELLOW)
        screen.blit(title_surface, (x, y))
        y += 26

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

    def start_insert(self):
        if self.next_insert_index >= len(self.next_insert_values):
            self.message = "No more prepared insert values. Click Reset to start again."
            return

        value = self.next_insert_values[self.next_insert_index]
        self.next_insert_index += 1

        if self.selected_tree_type == "red_black":
            self.rb_snapshots = self.current_tree.insert(value, record_steps=True)
            self.rb_snapshot_index = 0
            self.animation_progress = 0
            self.animation_type = "red_black_insert"

            if len(self.rb_snapshots) > 0:
                self.message = self.rb_snapshots[0]["message"]

        else:
            self.current_tree.insert(value)

            if self.selected_tree_type == "normal":
                self.message = f"Inserted {value}. The normal tree does not rebalance."
            else:
                self.message = f"Inserted {value}. The AVL tree rebalanced if needed."

    def start_preorder_animation(self):
        if self.current_tree is None:
            return

        self.traversal_order = self.current_tree.get_preorder_values()

        if len(self.traversal_order) == 0:
            return

        self.animation_type = "preorder"
        self.animation_progress = 0
        self.message = "Preorder traversal: Root → Left → Right."