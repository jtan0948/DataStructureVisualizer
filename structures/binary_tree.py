class VisualNode:
    def __init__(self, value, color="blue"):
        self.value = value
        self.color = color
        self.left = None
        self.right = None


class NormalBinarySearchTree:
    def __init__(self, values=None):
        self.root = None

        if values is not None:
            for value in values:
                self.insert(value)

    def clear(self):
        self.root = None

    def insert(self, value):
        new_node = VisualNode(value, "blue")

        if self.root is None:
            new_node.color = "green"
            self.root = new_node
            return True

        current = self.root

        while True:
            if value < current.value:
                if current.left is None:
                    current.left = new_node
                    return True
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    return True
                current = current.right

    def get_visual_root(self):
        return self.root

    def get_preorder_values(self):
        values = []

        def preorder(node):
            if node is None:
                return

            values.append(node.value)
            preorder(node.left)
            preorder(node.right)

        preorder(self.root)
        return values


class AVLNode(VisualNode):
    def __init__(self, value):
        super().__init__(value, "blue")
        self.height = 1


class AVLTree:
    def __init__(self, values=None):
        self.root = None

        if values is not None:
            for value in values:
                self.insert(value)

        if self.root is not None:
            self.root.color = "green"

    def clear(self):
        self.root = None

    def height(self, node):
        if node is None:
            return 0

        return node.height

    def update_height(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def get_balance(self, node):
        if node is None:
            return 0

        return self.height(node.left) - self.height(node.right)

    def right_rotate(self, y):
        x = y.left
        temp = x.right

        x.right = y
        y.left = temp

        self.update_height(y)
        self.update_height(x)

        return x

    def left_rotate(self, x):
        y = x.right
        temp = y.left

        y.left = x
        x.right = temp

        self.update_height(x)
        self.update_height(y)

        return y

    def insert(self, value):
        self.root = self._insert(self.root, value)

        if self.root is not None:
            self.reset_colors(self.root)
            self.root.color = "green"

        return True

    def _insert(self, node, value):
        if node is None:
            return AVLNode(value)

        if value < node.value:
            node.left = self._insert(node.left, value)
        else:
            node.right = self._insert(node.right, value)

        self.update_height(node)
        balance = self.get_balance(node)

        # Left Left case
        if balance > 1 and value < node.left.value:
            return self.right_rotate(node)

        # Right Right case
        if balance < -1 and value >= node.right.value:
            return self.left_rotate(node)

        # Left Right case
        if balance > 1 and value >= node.left.value:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # Right Left case
        if balance < -1 and value < node.right.value:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def reset_colors(self, node):
        if node is None:
            return

        node.color = "blue"
        self.reset_colors(node.left)
        self.reset_colors(node.right)

    def get_visual_root(self):
        return self.root

    def get_preorder_values(self):
        values = []

        def preorder(node):
            if node is None:
                return

            values.append(node.value)
            preorder(node.left)
            preorder(node.right)

        preorder(self.root)
        return values


class RedBlackNode:
    def __init__(self, value, color="red"):
        self.value = value
        self.color = color
        self.left = None
        self.right = None
        self.parent = None


class RedBlackTree:
    def __init__(self, values=None):
        self.root = None

        if values is not None:
            for value in values:
                self.insert(value, record_steps=False)

    def clear(self):
        self.root = None

    def get_color(self, node):
        if node is None:
            return "black"

        return node.color

    def left_rotate(self, x):
        y = x.right
        x.right = y.left

        if y.left is not None:
            y.left.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    def right_rotate(self, y):
        x = y.left
        y.left = x.right

        if x.right is not None:
            x.right.parent = y

        x.parent = y.parent

        if y.parent is None:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x

        x.right = y
        y.parent = x

    def insert(self, value, record_steps=True):
        steps = []

        new_node = RedBlackNode(value, "red")
        parent = None
        current = self.root

        while current is not None:
            parent = current

            if new_node.value < current.value:
                current = current.left
            else:
                current = current.right

        new_node.parent = parent

        if parent is None:
            self.root = new_node
        elif new_node.value < parent.value:
            parent.left = new_node
        else:
            parent.right = new_node

        if record_steps:
            steps.append(self.make_snapshot(f"Insert {value} as a red node."))

        self.fix_insert(new_node, steps, record_steps)

        if self.root is not None:
            self.root.color = "black"

        if record_steps:
            steps.append(self.make_snapshot("Make sure the root is black. Insertion finished."))

        return steps

    def fix_insert(self, node, steps, record_steps):
        while node.parent is not None and node.parent.color == "red":
            parent = node.parent
            grandparent = parent.parent

            if grandparent is None:
                break

            if parent == grandparent.left:
                uncle = grandparent.right

                if self.get_color(uncle) == "red":
                    parent.color = "black"
                    uncle.color = "black"
                    grandparent.color = "red"

                    if record_steps:
                        steps.append(self.make_snapshot(
                            "Parent and uncle are red: recolor parent and uncle black, grandparent red."
                        ))

                    node = grandparent

                else:
                    if node == parent.right:
                        node = parent
                        self.left_rotate(node)

                        if record_steps:
                            steps.append(self.make_snapshot(
                                "Left rotation: convert the case into a straight line."
                            ))

                    node.parent.color = "black"
                    node.parent.parent.color = "red"
                    self.right_rotate(node.parent.parent)

                    if record_steps:
                        steps.append(self.make_snapshot(
                            "Right rotation and recolor: fix the red-red conflict."
                        ))

            else:
                uncle = grandparent.left

                if self.get_color(uncle) == "red":
                    parent.color = "black"
                    uncle.color = "black"
                    grandparent.color = "red"

                    if record_steps:
                        steps.append(self.make_snapshot(
                            "Parent and uncle are red: recolor parent and uncle black, grandparent red."
                        ))

                    node = grandparent

                else:
                    if node == parent.left:
                        node = parent
                        self.right_rotate(node)

                        if record_steps:
                            steps.append(self.make_snapshot(
                                "Right rotation: convert the case into a straight line."
                            ))

                    node.parent.color = "black"
                    node.parent.parent.color = "red"
                    self.left_rotate(node.parent.parent)

                    if record_steps:
                        steps.append(self.make_snapshot(
                            "Left rotation and recolor: fix the red-red conflict."
                        ))

    def make_snapshot(self, message):
        return {
            "root": self.copy_as_visual_tree(self.root),
            "message": message
        }

    def copy_as_visual_tree(self, node):
        if node is None:
            return None

        copied = VisualNode(node.value, node.color)
        copied.left = self.copy_as_visual_tree(node.left)
        copied.right = self.copy_as_visual_tree(node.right)

        return copied

    def get_visual_root(self):
        return self.copy_as_visual_tree(self.root)

    def get_preorder_values(self):
        values = []

        def preorder(node):
            if node is None:
                return

            values.append(node.value)
            preorder(node.left)
            preorder(node.right)

        preorder(self.root)
        return values