# structures/linked_list.py


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, max_size=5):
        self.head = None
        self.size = 0
        self.max_size = max_size

    def append(self, value):
        if self.is_full():
            return False

        new_node = Node(value)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = new_node

        self.size += 1
        return True

    def remove_head(self):
        if self.is_empty():
            return None

        removed_value = self.head.value
        self.head = self.head.next
        self.size -= 1

        return removed_value

    def clear(self):
        self.head = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size >= self.max_size

    def get_values(self):
        values = []
        current = self.head

        while current is not None:
            values.append(current.value)
            current = current.next

        return values