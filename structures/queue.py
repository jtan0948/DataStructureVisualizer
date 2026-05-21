# structures/queue.py


class Queue:
    def __init__(self, max_size=5):
        self.items = []
        self.max_size = max_size

    def enqueue(self, value):
        if self.is_full():
            return False

        self.items.append(value)
        return True

    def dequeue(self):
        if self.is_empty():
            return None

        return self.items.pop(0)

    def peek_front(self):
        if self.is_empty():
            return None

        return self.items[0]

    def peek_rear(self):
        if self.is_empty():
            return None

        return self.items[-1]

    def clear(self):
        self.items.clear()

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        return len(self.items) >= self.max_size

    def get_items(self):
        return self.items.copy()