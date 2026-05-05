import pytest
from main import BinarySearchTree, Node

class TestBinarySearchTree:
    def test_insert_and_inorder(self):
        bst = BinarySearchTree()
        values = [50, 30, 70, 20, 40, 60, 80]
        for v in values:
            bst.insert(v)
        # Inorder should yield sorted order
        assert bst.inorder() == [20, 30, 40, 50, 60, 70, 80]

    def test_preorder_postorder_levelorder(self):
        bst = BinarySearchTree()
        values = [50, 30, 70, 20, 40, 60, 80]
        for v in values:
            bst.insert(v)
        # Preorder: root, left, right
        assert bst.preorder() == [50, 30, 20, 40, 70, 60, 80]
        # Postorder: left, right, root
        assert bst.postorder() == [20, 40, 30, 60, 80, 70, 50]
        # Level order: by levels
        assert bst.level_order() == [50, 30, 70, 20, 40, 60, 80]

    def test_search_present_absent(self):
        bst = BinarySearchTree()
        for v in [50, 30, 70, 20, 40, 60, 80]:
            bst.insert(v)
        assert bst.search(40) is True
        assert bst.search(50) is True
        assert bst.search(100) is False
        assert bst.search(15) is False

    def test_duplicate_ignored(self):
        bst = BinarySearchTree()
        bst.insert(10)
        bst.insert(10)
        bst.insert(10)
        # Inorder should contain only one 10
        assert bst.inorder() == [10]
        # Tree should not have duplicates
        assert bst.search(10) is True

    def test_empty_tree(self):
        bst = BinarySearchTree()
        assert bst.inorder() == []
        assert bst.preorder() == []
        assert bst.postorder() == []
        assert bst.level_order() == []
        assert bst.search(5) is False

    def test_single_node(self):
        bst = BinarySearchTree()
        bst.insert(42)
        assert bst.inorder() == [42]
        assert bst.preorder() == [42]
        assert bst.postorder() == [42]
        assert bst.level_order() == [42]
        assert bst.search(42) is True
        assert bst.search(0) is False

    def test_insert_none_raises(self):
        bst = BinarySearchTree()
        with pytest.raises(ValueError, match="Key cannot be None"):
            bst.insert(None)

    def test_incomparable_types_raises(self):
        bst = BinarySearchTree()
        bst.insert("hello")
        # Compare string with int -> TypeError
        with pytest.raises(TypeError, match="Cannot compare key with node key"):
            bst.insert(42)

        # Also check search for incomparable
        with pytest.raises(TypeError, match="Cannot compare key with node key"):
            bst.search(3.14)

    def test_left_heavy_unbalanced_tree(self):
        bst = BinarySearchTree()
        for i in range(100, 0, -1):  # 100 down to 1
            bst.insert(i)
        # Inorder should be 1..100
        expected = list(range(1, 101))
        assert bst.inorder() == expected
        # Search for some values
        assert bst.search(1) is True
        assert bst.search(50) is True
        assert bst.search(101) is False

    def test_right_heavy_unbalanced_tree(self):
        bst = BinarySearchTree()
        for i in range(1, 101):
            bst.insert(i)
        expected = list(range(1, 101))
        assert bst.inorder() == expected
        assert bst.search(100) is True

    def test_max_recursion_depth_exceeded(self):
        bst = BinarySearchTree()
        # Insert 1001 nodes in decreasing order to strain recursion (depth 1001 > MAX)
        # Actually MAX is 1000, so inserting > 1000 in a chain raises
        with pytest.raises(RuntimeError, match="Maximum recursion depth exceeded"):
            # Insert 1001 values in descending order
            for i in range(1001, 0, -1):
                bst.insert(i)