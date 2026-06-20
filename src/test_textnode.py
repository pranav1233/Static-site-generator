import unittest
from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq(self):
        node3 = TextNode("This is an example",TextType.ITALIC)
        node4 = TextNode("This is not an example",TextType.ITALIC)
        self.assertNotEqual(node3,node4)

    def test_url(self):
        node5 = TextNode("This is an example",TextType.CODE,"www.dev.com")
        node6 = TextNode("This is an example",TextType.CODE,"www.dev.com")
        self.assertEqual(node5,node6)

    def test_url_not_eq(self):
        node7 = TextNode("This is an example",TextType.ITALIC,"www.dev.com")
        node8 = TextNode("This is an example",TextType.ITALIC,"www.dev.in")
        self.assertNotEqual(node7,node8)

    def test_testtype_not_eq(self):
        node9 = TextNode("This is example",TextType.IMAGE)
        node10 = TextNode("This is example",TextType.LINK)
        self.assertNotEqual(node9,node10)

    def test_no_url(self):
        node11 = TextNode("This is it", TextType.BOLD)
        node12 = TextNode("This is it", TextType.BOLD,"www.superman.com")
        self.assertNotEqual(node11,node12)

if __name__ == "__main__":
    unittest.main()