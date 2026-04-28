"""Main module demonstrating tree traversal

This module demonstrates the creation and manipulation of a binary search tree,
including adding elements and printing the tree structure.

@author Tree Traversal Demo
"""

from tree import Tree
from node import Node

tree = Tree()

tree.add(3)
tree.add(4)
tree.add(0)
tree.add(8)
tree.add(2)
tree.printTree()
