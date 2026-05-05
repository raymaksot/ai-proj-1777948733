from collections import deque

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BinarySearchTree:
    MAX_RECURSION_DEPTH = 1000  # Prevent hitting Python's recursion limit

    def __init__(self):
        self.root = None

    def insert(self, key):
        if key is None:
            raise ValueError("Key cannot be None")
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key, depth=0):
        if depth > self.MAX_RECURSION_DEPTH:
            raise RuntimeError("Maximum recursion depth exceeded; tree is too deep")
        try:
            if key < node.key:
                if node.left is None:
                    node.left = Node(key)
                else:
                    self._insert_recursive(node.left, key, depth + 1)
            elif key > node.key:
                if node.right is None:
                    node.right = Node(key)
                else:
                    self._insert_recursive(node.right, key, depth + 1)
            # key == node.key is ignored (no duplicate)
        except TypeError as e:
            raise TypeError("Cannot compare key with node key; ensure keys are comparable") from e

    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key, depth=0):
        if depth > self.MAX_RECURSION_DEPTH:
            raise RuntimeError("Maximum recursion depth exceeded; tree is too deep")
        if node is None:
            return False
        try:
            if key == node.key:
                return True
            elif key < node.key:
                return self._search_recursive(node.left, key, depth + 1)
            else:
                return self._search_recursive(node.right, key, depth + 1)
        except TypeError as e:
            raise TypeError("Cannot compare key with node key; ensure keys are comparable") from e

    def inorder(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result, depth=0):
        if depth > self.MAX_RECURSION_DEPTH:
            raise RuntimeError("Maximum recursion depth exceeded; tree is too deep")
        if node:
            self._inorder_recursive(node.left, result, depth + 1)
            result.append(node.key)
            self._inorder_recursive(node.right, result, depth + 1)

    def preorder(self):
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, node, result, depth=0):
        if depth > self.MAX_RECURSION_DEPTH:
            raise RuntimeError("Maximum recursion depth exceeded; tree is too deep")
        if node:
            result.append(node.key)
            self._preorder_recursive(node.left, result, depth + 1)
            self._preorder_recursive(node.right, result, depth + 1)

    def postorder(self):
        result = []
        self._postorder_recursive(self.root, result)
        return result

    def _postorder_recursive(self, node, result, depth=0):
        if depth > self.MAX_RECURSION_DEPTH:
            raise RuntimeError("Maximum recursion depth exceeded; tree is too deep")
        if node:
            self._postorder_recursive(node.left, result, depth + 1)
            self._postorder_recursive(node.right, result, depth + 1)
            result.append(node.key)

    def level_order(self):
        if not self.root:
            return []
        result = []
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.key)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result

def main():
    bst = BinarySearchTree()
    values = [50, 30, 70, 20, 40, 60, 80]
    for v in values:
        bst.insert(v)

    print("Inorder traversal:", bst.inorder())
    print("Preorder traversal:", bst.preorder())
    print("Postorder traversal:", bst.postorder())
    print("Level-order traversal:", bst.level_order())

    print("Search 40:", bst.search(40))
    print("Search 123:", bst.search(123))

if __name__ == "__main__":
    main()