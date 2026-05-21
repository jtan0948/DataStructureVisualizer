# structures/graph.py


class Graph:
    def __init__(self, max_nodes=6):
        self.adjacency_list = {}
        self.max_nodes = max_nodes

    def add_node(self, label):
        if self.is_full():
            return False

        if label in self.adjacency_list:
            return False

        self.adjacency_list[label] = []
        return True

    def add_edge(self, node1, node2):
        if node1 not in self.adjacency_list:
            return False

        if node2 not in self.adjacency_list:
            return False

        if node1 == node2:
            return False

        if node2 not in self.adjacency_list[node1]:
            self.adjacency_list[node1].append(node2)

        if node1 not in self.adjacency_list[node2]:
            self.adjacency_list[node2].append(node1)

        return True

    def clear(self):
        self.adjacency_list.clear()

    def is_full(self):
        return len(self.adjacency_list) >= self.max_nodes

    def is_empty(self):
        return len(self.adjacency_list) == 0

    def get_nodes(self):
        return list(self.adjacency_list.keys())

    def get_edges(self):
        edges = []

        for node in self.adjacency_list:
            for neighbor in self.adjacency_list[node]:
                edge = tuple(sorted((node, neighbor)))

                if edge not in edges:
                    edges.append(edge)

        return edges

    def get_adjacency_list(self):
        copied_list = {}

        for node, neighbors in self.adjacency_list.items():
            copied_list[node] = neighbors.copy()

        return copied_list

    def bfs(self, start_node):
        if start_node not in self.adjacency_list:
            return []

        visited = set()
        queue = [start_node]
        traversal_order = []

        visited.add(start_node)

        while queue:
            current = queue.pop(0)
            traversal_order.append(current)

            for neighbor in self.adjacency_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return traversal_order