from textnode import TextType,TextNode
from htmlnode import HTMLNode
from leafnode import LeafNode
from parentnode import ParentNode
from split_nodes_delimiter import split_nodes_delimiter


def main():
    node=TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
    print(node)

    htmlnode = HTMLNode(tag="p",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",})
    print(htmlnode)

    leafnode = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
    
    print(leafnode)
    print(leafnode.to_html())

    leafnode2 = LeafNode("p", "This is a paragraph of text.").to_html()
    print(leafnode2)

    pnode = ParentNode(
        "p",
        [
            LeafNode("b", "Bold text"),
            LeafNode(None, "Normal text"),
            LeafNode("i", "italic text"),
            LeafNode(None, "Normal text"),
        ],
    )
    print(pnode)
    print(pnode.to_html())

    #test split node delimiter

    node = TextNode("This is text with a `code block` word", TextType.TEXT)
    newdelnode = split_nodes_delimiter([node], "`", TextType.CODE)

    print(newdelnode)

main()
