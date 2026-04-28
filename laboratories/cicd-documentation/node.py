"""Node module for binary tree structure

Defines the Node class used in binary tree implementations.

@author Tree Implementation
"""


class Node:
    """Node class for binary tree
    
    Represents a single node in a binary search tree with data and left/right child pointers.
    
    @author Tree Implementation
    """

    def __init__(self, data):
        """Initialize a new Node with given data
        
        Args:
            data (int): The value to store in this node
            
        Returns:
            None
        """
        self.left = None
        self.right = None
        self.data = data

