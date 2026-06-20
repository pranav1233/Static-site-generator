import unittest
from leafnode import LeafNode

class TestTextNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node1 = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node1.to_html(),'<a href="https://www.google.com">Click me!</a>')

    def test_leaf_to_html_p_a(self):
        node2 = LeafNode("p", "Hello, world!")
        node3 = LeafNode("a", "Hello, world!")
        self.assertNotEqual(node2.to_html(), node3.to_html())

if __name__ == "__main__":
    unittest.main()