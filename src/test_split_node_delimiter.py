import unittest
from split_nodes_delimiter import split_nodes_delimiter
from textnode import TextNode,TextType

class TestTextNode(unittest.TestCase):
    def test_split_eq(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(new_nodes,[TextNode("This is text with a " , TextType.TEXT, None), TextNode("code block", TextType.CODE, None), TextNode( " word", TextType.TEXT, None)])

    def test_bold_eq(self):
        node1 = TextNode("This is text with a **bold block** word", TextType.TEXT)
        new_node1 = split_nodes_delimiter([node1],"**",TextType.BOLD)
        self.assertEqual(new_node1,[TextNode("This is text with a " , TextType.TEXT, None), TextNode("bold block", TextType.BOLD, None), TextNode( " word", TextType.TEXT, None)])

    def test_italic_eq(self):
        node2 = TextNode("This is text with a _italic block_ word", TextType.TEXT)
        new_node2 = split_nodes_delimiter([node2],"_",TextType.ITALIC)
        self.assertEqual(new_node2,[TextNode("This is text with a " , TextType.TEXT, None), TextNode("italic block", TextType.ITALIC, None), TextNode( " word", TextType.TEXT, None)])
        
    def test_invalid_delimiter(self):
        node3 = TextNode("This is text with a _italic block_ word", TextType.TEXT)
        with self.assertRaises(Exception):
            split_nodes_delimiter([node3],"~",TextType.CODE)

    def test_only_text(self):
        node4 =TextNode("This is text with a italic block word", TextType.TEXT)
        new_node4 = split_nodes_delimiter([node4],"_",TextType.ITALIC)
        self.assertEqual(new_node4,[TextNode("This is text with a italic block word",TextType.TEXT, None)])


if __name__ == "__main__":
    unittest.main()