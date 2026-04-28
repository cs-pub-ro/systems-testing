from node import Node


class Tree:
    """
    Tree class for a binary search tree.
    """

    def __init__(self):
        """
        Constructor for Tree class.

        @return None
        """
        self.root = None

    def getRoot(self):
        """
        Get the root of the tree.

        @return Root node of the tree or None if the tree is empty.
        """
        return self.root

    def add(self, data):
        """
        Add data to the tree.

        @param data Value that will be inserted in the tree.
        @return None
        """
        if self.root is None:
            self.root = Node(data)
        else:
            self._add(data, self.root)

    def _add(self, data, node):
        """
        Recursive helper method for adding data to the tree.

        @param data Value that will be inserted in the tree.
        @param node Current node used during traversal.
        @return None
        """
        if data < node.data:
            if node.left is not None:
                self._add(data, node.left)
            else:
                node.left = Node(data)
        else:
            if node.right is not None:
                self._add(data, node.right)
            else:
                node.right = Node(data)

    def find(self, data):
        """
        Find a value in the tree.

        @param data Value to search for.
        @return Node containing the searched value, or None if the value does not exist.
        """
        if self.root is not None:
            return self._find(data, self.root)
        return None

    def _find(self, data, node):
        """
        Recursive helper method for finding a value in the tree.

        @param data Value to search for.
        @param node Current node used during traversal.
        @return Node containing the searched value, or None if the value does not exist.
        """
        if data == node.data:
            return node

        if data < node.data and node.left is not None:
            return self._find(data, node.left)

        if data > node.data and node.right is not None:
            return self._find(data, node.right)

        return None

    def deleteTree(self):
        """
        Delete the tree by removing the root reference.

        @return None
        """
        self.root = None

    def printTree(self):
        """
        Print the tree using inorder traversal.

        @return None
        """
        if self.root is not None:
            self._printInorderTree(self.root)

    def _printInorderTree(self, node):
        """
        Print the tree using inorder traversal: left, root, right.

        @param node Current node used during traversal.
        @return None
        """
        if node is not None:
            self._printInorderTree(node.left)
            print(str(node.data) + ' ')
            self._printInorderTree(node.right)

    def _printPreorderTree(self, node):
        """
        Print the tree using preorder traversal: root, left, right.

        @param node Current node used during traversal.
        @return None
        """
        if node is not None:
            print(str(node.data) + ' ')
            self._printPreorderTree(node.left)
            self._printPreorderTree(node.right)

    def _printPostorderTree(self, node):
        """
        Print the tree using postorder traversal: left, right, root.

        @param node Current node used during traversal.
        @return None
        """
        if node is not None:
            self._printPostorderTree(node.left)
            self._printPostorderTree(node.right)
            print(str(node.data) + ' ')
