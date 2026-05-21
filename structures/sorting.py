class SortingArray:
    def __init__(self, values=None):
        if values is None:
            values = [50, 20, 80, 30, 70, 40, 60]

        self.original_values = values.copy()
        self.algorithm = "bubble"

        self.values = []
        self.pass_index = 0
        self.inner_index = 0
        self.min_index = 0

        self.reset()

    def set_algorithm(self, algorithm):
        if algorithm not in ("bubble", "selection", "insertion"):
            raise ValueError("Unknown sorting algorithm")

        self.algorithm = algorithm
        self.reset()

    def reset(self):
        self.values = self.original_values.copy()

        if self.algorithm == "bubble":
            self.pass_index = 0
            self.inner_index = 0

        elif self.algorithm == "selection":
            self.pass_index = 0
            self.inner_index = 1
            self.min_index = 0

        elif self.algorithm == "insertion":
            self.pass_index = 1
            self.inner_index = 0

    def get_values(self):
        return self.values.copy()

    def is_sorted(self):
        for i in range(len(self.values) - 1):
            if self.values[i] > self.values[i + 1]:
                return False

        return True

    def sort_step(self):
        if self.algorithm == "bubble":
            return self.bubble_sort_step()

        elif self.algorithm == "selection":
            return self.selection_sort_step()

        elif self.algorithm == "insertion":
            return self.insertion_sort_step()

    def bubble_sort_step(self):
        n = len(self.values)

        if n <= 1 or self.is_sorted() or self.pass_index >= n - 1:
            return {
                "done": True,
                "before": self.values.copy(),
                "after": self.values.copy(),
                "indices": None,
                "swapped": False,
                "message": "Array is already sorted."
            }

        if self.inner_index >= n - self.pass_index - 1:
            self.inner_index = 0
            self.pass_index += 1

        if self.pass_index >= n - 1:
            return {
                "done": True,
                "before": self.values.copy(),
                "after": self.values.copy(),
                "indices": None,
                "swapped": False,
                "message": "Array is already sorted."
            }

        left_index = self.inner_index
        right_index = self.inner_index + 1

        before = self.values.copy()
        swapped = False

        if self.values[left_index] > self.values[right_index]:
            self.values[left_index], self.values[right_index] = (
                self.values[right_index],
                self.values[left_index]
            )
            swapped = True

        after = self.values.copy()

        self.inner_index += 1

        if self.inner_index >= n - self.pass_index - 1:
            self.inner_index = 0
            self.pass_index += 1

        left_value = before[left_index]
        right_value = before[right_index]

        if swapped:
            message = f"Compare {left_value} and {right_value}: swap."
        else:
            message = f"Compare {left_value} and {right_value}: no swap."

        return {
            "done": False,
            "before": before,
            "after": after,
            "indices": (left_index, right_index),
            "swapped": swapped,
            "message": message
        }

    def selection_sort_step(self):
        n = len(self.values)

        if n <= 1 or self.is_sorted() or self.pass_index >= n - 1:
            return {
                "done": True,
                "before": self.values.copy(),
                "after": self.values.copy(),
                "indices": None,
                "swapped": False,
                "message": "Array is already sorted."
            }

        if self.inner_index <= self.pass_index:
            self.inner_index = self.pass_index + 1
            self.min_index = self.pass_index

        if self.inner_index < n:
            current_min_index = self.min_index
            compare_index = self.inner_index

            before = self.values.copy()

            if self.values[compare_index] < self.values[current_min_index]:
                self.min_index = compare_index
                message = (
                    f"Compare {before[compare_index]} with current minimum "
                    f"{before[current_min_index]}: new minimum found."
                )
            else:
                message = (
                    f"Compare {before[compare_index]} with current minimum "
                    f"{before[current_min_index]}: keep current minimum."
                )

            self.inner_index += 1

            return {
                "done": False,
                "before": before,
                "after": self.values.copy(),
                "indices": (current_min_index, compare_index),
                "swapped": False,
                "message": message
            }

        before = self.values.copy()

        left_index = self.pass_index
        right_index = self.min_index
        swapped = False

        if left_index != right_index:
            self.values[left_index], self.values[right_index] = (
                self.values[right_index],
                self.values[left_index]
            )
            swapped = True
            message = f"Move minimum {before[right_index]} to position {left_index}: swap."
        else:
            message = f"Position {left_index} already has the minimum value."

        after = self.values.copy()

        self.pass_index += 1
        self.inner_index = self.pass_index + 1
        self.min_index = self.pass_index

        return {
            "done": False,
            "before": before,
            "after": after,
            "indices": (left_index, right_index),
            "swapped": swapped,
            "message": message
        }

    def insertion_sort_step(self):
        n = len(self.values)

        if n <= 1 or self.is_sorted() or self.pass_index >= n:
            return {
                "done": True,
                "before": self.values.copy(),
                "after": self.values.copy(),
                "indices": None,
                "swapped": False,
                "message": "Array is already sorted."
            }

        if self.inner_index < 0:
            self.pass_index += 1
            self.inner_index = self.pass_index - 1

            if self.pass_index >= n:
                return {
                    "done": True,
                    "before": self.values.copy(),
                    "after": self.values.copy(),
                    "indices": None,
                    "swapped": False,
                    "message": "Array is already sorted."
                }

        left_index = self.inner_index
        right_index = self.inner_index + 1

        before = self.values.copy()
        swapped = False

        if self.values[left_index] > self.values[right_index]:
            self.values[left_index], self.values[right_index] = (
                self.values[right_index],
                self.values[left_index]
            )
            swapped = True
            self.inner_index -= 1

            message = f"Compare {before[left_index]} and {before[right_index]}: move smaller value left."
        else:
            self.pass_index += 1
            self.inner_index = self.pass_index - 1

            message = f"Compare {before[left_index]} and {before[right_index]}: correct order."

        after = self.values.copy()

        return {
            "done": False,
            "before": before,
            "after": after,
            "indices": (left_index, right_index),
            "swapped": swapped,
            "message": message
        }