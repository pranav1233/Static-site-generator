from extract_image_link import extract_markdown_images,extract_markdown_links
from textnode import TextNode,TextType

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    res=[]
    for node in old_nodes:
        if node.text_type == TextType.TEXT:
            images_in_node = extract_markdown_images(node.text)
            remaining = node.text

            for image in images_in_node:
                spl = remaining.split(f"![{image[0]}]({image[1]})",2)
                res.append(TextNode(text=spl[0],text_type=TextType.TEXT))
                res.append(TextNode(text=image[0],text_type=TextType.IMAGE,url=image[1]))
                remaining = spl[1]

            if remaining != "":
                res.append(TextNode(text=remaining,text_type=TextType.TEXT))
        else:
            res.append(node)
    return res

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    res=[]
    for node in old_nodes:
        if node.text_type == TextType.TEXT:
            link_in_node = extract_markdown_links(node.text)
            remaining = node.text

            for link in link_in_node:
                spl = remaining.split(f"[{link[0]}]({link[1]})",2)
                res.append(TextNode(text=spl[0],text_type=TextType.TEXT))
                res.append(TextNode(text=link[0],text_type=TextType.LINK,url=link[1]))
                remaining = spl[1]

            if remaining != "":
                res.append(TextNode(text=remaining,text_type=TextType.TEXT))
        else:
            res.append(node)
    return res