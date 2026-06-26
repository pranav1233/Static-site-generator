import unittest
from split_md_image_link import split_nodes_image,split_nodes_link
from textnode import TextNode,TextType
from text_to_textnodes import text_to_textnodes

class TestTextNode(unittest.TestCase):
    def test_complete_split(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        res = text_to_textnodes(text)

        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ], res,
        )

    def test_complete_split_1(self):
        text = "This is text with an italic word and a code block and an obi wan image https://i.imgur.com/fJRm4Vk.jpeg and a link https://boot.dev"
        res = text_to_textnodes(text)

        self.assertListEqual(
            [
                TextNode("This is text with an italic word and a code block and an obi wan image https://i.imgur.com/fJRm4Vk.jpeg and a link https://boot.dev", TextType.TEXT),
            ], res,
        )

    def test_complete_split_2(self):
        text = "This is **text** with an **italic word** and a **code block** and an obi wan image **https://i.imgur.com/fJRm4Vk.jpeg** and a link **https://boot.dev**"
        res = text_to_textnodes(text)

        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic word", TextType.BOLD),
                TextNode(" and a ", TextType.TEXT),
                TextNode("code block", TextType.BOLD),
                TextNode(" and an obi wan image ", TextType.TEXT),
                TextNode("https://i.imgur.com/fJRm4Vk.jpeg", TextType.BOLD),
                TextNode(" and a link ", TextType.TEXT),
                TextNode("https://boot.dev", TextType.BOLD),

            ], res,
        )


if __name__ == "__main__":
    unittest.main()