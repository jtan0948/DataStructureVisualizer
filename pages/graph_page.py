# pages/graph_page.py

import pygame

from settings import (
    WHITE, BLACK, DARK_BG, PANEL,
    BLUE, GREEN, YELLOW, RED, GRAY
)
from ui.button import Button
from structures.graph import Graph


class GraphPage:
    def __init__(self, app):
        self.app = app

        self.title_font = pygame.font.SysFont("arial", 46, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)
        self.info_font = pygame.font.SysFont("arial", 20)

        self.graph = Graph(max_nodes=6)

        self.buttons = {
            "add_node": Button(720, 150, 190, 50, "Add Node", self.text_font),
            "add_edge": Button(720, 220, 190, 50, "Add Edge", self.text_font),
            "bfs": Button(720, 290, 190, 50, "BFS", self.text_font),
            "reset": Button(720, 360, 190, 50, "Reset", self.text_font),
            "back": Button(720, 430, 190, 50, "Back", self.text_font),
        }

        self.node_labels = ["A", "B", "C", "D", "E", "F"]

        self.edge_sequence = [
            ("A", "B"),
            ("A", "C"),
            ("B", "D"),
            ("C", "E"),
            ("D", "F"),
            ("E", "F"),
            ("B", "E"),
        ]

        self.next_node_index = 0
        self.next_edge_index = 0

        self.animation_type = None
        self.animation_progress = 0
        self.bfs_order = []

        self.message = "Graph uses nodes and edges to represent relationships."

        self.reset()

    def reset(self):
        self.graph.clear()

        self.graph.add_node("A")
        self.graph.add_node("B")
        self.graph.add_node("C")
        self.graph.add_edge("A", "B")
        self.graph.add_edge("A", "C")

        self.next_node_index = 3
        self.next_edge_index = 2

        self.animation_type = None
        self.animation_progress = 0
        self.bfs_order = []

        self.message = "Graph uses nodes and edges to represent relationships."

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.app.change_page("menu")

        if self.animation_type is not None:
            return

        if self.buttons["add_node"].is_clicked(event):
            self.add_next_node()

        elif self.buttons["add_edge"].is_clicked(event):
            self.add_next_edge()

        elif self.buttons["bfs"].is_clicked(event):
            self.start_bfs_animation()

        elif self.buttons["reset"].is_clicked(event):
            self.reset()

        elif self.buttons["back"].is_clicked(event):
            self.app.change_page("menu")

    def update(self):
        if self.animation_type is None:
            return

        self.animation_progress += 0.025

        if self.animation_progress >= 1:
            self.animation_type = None
            self.animation_progress = 0

            if self.bfs_order:
                order_text = " → ".join(self.bfs_order)
                self.message = f"BFS order: {order_text}"

    def draw(self, screen):
        screen.fill(DARK_BG)

        self.draw_title(screen)
        self.draw_graph_area(screen)
        self.draw_buttons(screen)
        self.draw_explanation(screen)

    def draw_title(self, screen):
        title = self.title_font.render("Graph Visualizer", True, YELLOW)
        screen.blit(title, (40, 30))

        subtitle = self.small_font.render(
            "A graph stores nodes and the connections between them.",
            True,
            WHITE
        )
        screen.blit(subtitle, (40, 85))

        hint = self.small_font.render("Press ESC to return to menu", True, GRAY)
        screen.blit(hint, (40, 115))

    def draw_graph_area(self, screen):
        panel_rect = pygame.Rect(50, 160, 630, 325)
        pygame.draw.rect(screen, PANEL, panel_rect, border_radius=16)

        positions = {
            "A": (365, 230),
            "B": (230, 320),
            "C": (500, 320),
            "D": (180, 415),
            "E": (550, 415),
            "F": (365, 415),
        }

        nodes = self.graph.get_nodes()
        edges = self.graph.get_edges()

        active_node = None

        if self.animation_type == "bfs" and self.bfs_order:
            active_index = min(
                int(self.animation_progress * len(self.bfs_order)),
                len(self.bfs_order) - 1
            )
            active_node = self.bfs_order[active_index]

        # Draw edges first.
        for node1, node2 in edges:
            if node1 in positions and node2 in positions:
                pygame.draw.line(
                    screen,
                    WHITE,
                    positions[node1],
                    positions[node2],
                    3
                )

        # Draw nodes.
        for node in nodes:
            if node not in positions:
                continue

            if node == active_node:
                color = YELLOW
            elif node == "A":
                color = GREEN
            else:
                color = BLUE

            self.draw_node(screen, positions[node], node, color)

        # Draw adjacency list.
        adjacency_list = self.graph.get_adjacency_list()

        x = 80
        y = 495

        label = self.small_font.render("Adjacency List:", True, YELLOW)
        screen.blit(label, (x, y))
        y += 28

        line_parts = []

        for node in nodes:
            neighbors = ", ".join(adjacency_list[node])
            line_parts.append(f"{node}: [{neighbors}]")

        adjacency_text = "    ".join(line_parts)
        text_surface = self.small_font.render(adjacency_text, True, WHITE)
        screen.blit(text_surface, (x, y))

        message_surface = self.small_font.render(self.message, True, YELLOW)
        message_rect = message_surface.get_rect(center=(panel_rect.centerx, panel_rect.bottom - 20))
        screen.blit(message_surface, message_rect)

    def draw_node(self, screen, position, label, color):
        x, y = position

        pygame.draw.circle(screen, color, (x, y), 35)
        pygame.draw.circle(screen, WHITE, (x, y), 35, 2)

        text_color = BLACK if color == YELLOW else WHITE
        text = self.text_font.render(label, True, text_color)
        text_rect = text.get_rect(center=(x, y))
        screen.blit(text, text_rect)

    def draw_buttons(self, screen):
        for button in self.buttons.values():
            button.draw(screen)

    def draw_explanation(self, screen):
        title = "Operation explanation:"

        lines = [
            "Add Node: add one new vertex to the graph.",
            "Add Edge: connect two existing vertices.",
            "BFS: visit nodes level by level using a queue."
        ]

        x = 80
        y = 550
        max_width = 850
        line_height = 19

        title_surface = self.info_font.render(title, True, YELLOW)
        screen.blit(title_surface, (x, y))
        y += 22

        for line in lines:
            y = self.draw_wrapped_text(
                screen,
                line,
                x,
                y,
                max_width,
                self.info_font,
                WHITE,
                line_height
            )
            y += 1   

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

    def add_next_node(self):
        if self.next_node_index >= len(self.node_labels):
            self.message = "Maximum number of nodes reached."
            return

        label = self.node_labels[self.next_node_index]
        success = self.graph.add_node(label)

        if success:
            self.message = f"Added node {label}."
            self.next_node_index += 1
        else:
            self.message = "Cannot add more nodes."

    def add_next_edge(self):
        while self.next_edge_index < len(self.edge_sequence):
            node1, node2 = self.edge_sequence[self.next_edge_index]
            self.next_edge_index += 1

            if node1 in self.graph.get_nodes() and node2 in self.graph.get_nodes():
                success = self.graph.add_edge(node1, node2)

                if success:
                    self.message = f"Added edge {node1} - {node2}."
                    return

        self.message = "No available edge to add."

    def start_bfs_animation(self):
        if self.graph.is_empty():
            self.message = "Graph is empty."
            return

        self.bfs_order = self.graph.bfs("A")
        self.animation_type = "bfs"
        self.animation_progress = 0
        self.message = "BFS is visiting nodes..."