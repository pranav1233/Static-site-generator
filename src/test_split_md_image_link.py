import unittest
from split_md_image_link import split_nodes_image,split_nodes_link
from textnode import TextNode,TextType

class TestTextNode(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node1 = TextNode(
            "This is text with an [somelink](https://www.youtu.com) and another [second link](https://insta.com)",
            TextType.TEXT,
        )
        new_nodes1 = split_nodes_link([node1])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("somelink", TextType.LINK, "https://www.youtu.com"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second link", TextType.LINK, "https://insta.com"
                ),
            ],
            new_nodes1,
        )

    def test_split_only_text(self):
        node2 = TextNode(
            "This is text with only text and more and more and more text as well",
            TextType.TEXT,
        )
        new_nodes2 = split_nodes_link([node2])
        self.assertListEqual(
            [
                TextNode("This is text with only text and more and more and more text as well", TextType.TEXT),
            ],
            new_nodes2,
        )

    
    def test_split_only_text_image(self):
        node3 = TextNode(
            "This is text with only text and more and more and more text as well",
            TextType.TEXT,
        )
        new_nodes3 = split_nodes_image([node3])
        self.assertListEqual(
            [
                TextNode("This is text with only text and more and more and more text as well", TextType.TEXT),
            ],
            new_nodes3,
        )


if __name__ == "__main__":
    unittest.main()