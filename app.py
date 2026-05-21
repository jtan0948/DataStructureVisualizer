# app.py

import pygame
import sys

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from pages.menu_page import MenuPage
from pages.stack_page import StackPage
from pages.queue_page import QueuePage
from pages.linked_list_page import LinkedListPage
from pages.binary_tree_page import BinaryTreePage
from pages.sorting_page import SortingPage
from pages.graph_page import GraphPage
from pages.binary_search_page import BinarySearchPage

class App:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Data Structure Visualizer")

        self.clock = pygame.time.Clock()
        self.running = True

        self.pages = {
            "menu": MenuPage(self),
            "stack": StackPage(self),
            "queue": QueuePage(self),
            "linked_list": LinkedListPage(self),
            "binary_tree": BinaryTreePage(self),
            "sorting": SortingPage(self),
            "graph": GraphPage(self),
            "binary_search": BinarySearchPage(self),
        }

        self.current_page = self.pages["menu"]

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.stop()
            else:
                self.current_page.handle_event(event)

    def update(self):
        self.current_page.update()

    def draw(self):
        self.current_page.draw(self.screen)

    def change_page(self, page_name):
        if page_name in self.pages:
            self.current_page = self.pages[page_name]
            self.current_page.reset()

    def stop(self):
        self.running = False
        