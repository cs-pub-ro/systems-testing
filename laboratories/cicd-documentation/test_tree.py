"""Unit tests for Tree class and traversal methods

This module provides comprehensive tests for the Tree class,
including tests for the find() method and tree traversal operations.

@author Test Suite
"""

import pytest
from tree import Tree
from node import Node


class TestTreeFind:
    """Test cases for Tree.find() method"""
    
    def test_find_existing_node_in_root(self):
        """Test finding data that is in the root node"""
        tree = Tree()
        tree.add(5)
        result = tree.find(5)
        assert result is not None
        assert result.data == 5

    def test_find_existing_node_in_left_subtree(self):
        """Test finding data that is in the left subtree"""
        tree = Tree()
        tree.add(5)
        tree.add(3)
        tree.add(1)
        result = tree.find(3)
        assert result is not None
        assert result.data == 3

    def test_find_existing_node_in_right_subtree(self):
        """Test finding data that is in the right subtree"""
        tree = Tree()
        tree.add(5)
        tree.add(7)
        tree.add(9)
        result = tree.find(7)
        assert result is not None
        assert result.data == 7

    def test_find_nonexistent_node(self):
        """Test finding data that does not exist in the tree"""
        tree = Tree()
        tree.add(5)
        tree.add(3)
        tree.add(7)
        result = tree.find(10)
        assert result is None

    def test_find_in_empty_tree(self):
        """Test finding data in an empty tree"""
        tree = Tree()
        result = tree.find(5)
        assert result is None

    def test_find_leaf_node(self):
        """Test finding data in a leaf node"""
        tree = Tree()
        tree.add(5)
        tree.add(3)
        tree.add(7)
        tree.add(1)
        result = tree.find(1)
        assert result is not None
        assert result.data == 1

    def test_find_complex_tree(self):
        """Test finding in a more complex tree structure"""
        tree = Tree()
        values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 65]
        for val in values:
            tree.add(val)
        
        # Test finding various nodes
        assert tree.find(50).data == 50  # root
        assert tree.find(20).data == 20  # left subtree
        assert tree.find(80).data == 80  # right subtree
        assert tree.find(10).data == 10  # deep left
        assert tree.find(65).data == 65  # deep right
        assert tree.find(100) is None    # not found


class TestTreeTraversal:
    """Test cases for tree traversal methods"""
    
    def test_preorder_traversal(self):
        """Test preorder traversal (Root -> Left -> Right)"""
        tree = Tree()
        tree.add(1)
        tree.add(0)
        tree.add(2)
        # Expected preorder: 1 0 2
        # This test verifies the method can be called without errors
        tree._printPreorderTree(tree.root)

    def test_postorder_traversal(self):
        """Test postorder traversal (Left -> Right -> Root)"""
        tree = Tree()
        tree.add(1)
        tree.add(0)
        tree.add(2)
        # Expected postorder: 0 2 1
        # This test verifies the method can be called without errors
        tree._printPostorderTree(tree.root)

    def test_inorder_traversal_existing(self):
        """Test that inorder traversal still works"""
        tree = Tree()
        tree.add(1)
        tree.add(0)
        tree.add(2)
        # Expected inorder: 0 1 2
        tree._printInorderTree(tree.root)


class TestTreeAdd:
    """Test cases for Tree.add() method"""
    
    def test_add_to_empty_tree(self):
        """Test adding first element to empty tree"""
        tree = Tree()
        tree.add(5)
        assert tree.root is not None
        assert tree.root.data == 5

    def test_add_multiple_elements(self):
        """Test adding multiple elements"""
        tree = Tree()
        tree.add(5)
        tree.add(3)
        tree.add(7)
        assert tree.root.data == 5
        assert tree.root.left.data == 3
        assert tree.root.right.data == 7

    def test_add_maintains_bst_property(self):
        """Test that BST property is maintained"""
        tree = Tree()
        values = [50, 30, 70, 20, 40, 60, 80]
        for val in values:
            tree.add(val)
        
        # Verify BST property at each node
        assert tree.root.data == 50
        assert tree.root.left.data == 30
        assert tree.root.right.data == 70


class TestTreeBasics:
    """Test basic tree operations"""
    
    def test_get_root(self):
        """Test getRoot() method"""
        tree = Tree()
        assert tree.getRoot() is None
        tree.add(5)
        assert tree.getRoot().data == 5

    def test_delete_tree(self):
        """Test deleteTree() method"""
        tree = Tree()
        tree.add(5)
        tree.add(3)
        tree.deleteTree()
        assert tree.root is None


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
