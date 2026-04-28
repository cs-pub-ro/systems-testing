import unittest

from tree import Tree


class TestTreeFind(unittest.TestCase):
    def setUp(self):
        self.tree = Tree()
        for value in [3, 4, 0, 8, 2]:
            self.tree.add(value)

    def test_find_existing_value(self):
        node = self.tree._find(2, self.tree.getRoot())

        self.assertIsNotNone(node)
        self.assertEqual(node.data, 2)

    def test_find_missing_value(self):
        node = self.tree._find(10, self.tree.getRoot())

        self.assertIsNone(node)

    def test_find_root_value(self):
        node = self.tree._find(3, self.tree.getRoot())

        self.assertIsNotNone(node)
        self.assertEqual(node.data, 3)


if __name__ == '__main__':
    unittest.main()
