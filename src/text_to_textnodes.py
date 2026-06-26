from textnode import TextNode,TextType
from split_nodes_delimiter import split_nodes_delimiter
from split_md_image_link import split_nodes_image,split_nodes_link

def text_to_textnodes(text) -> list[TextNode]:
    input = [TextNode(text= text,text_type=TextType.TEXT)]

    result = split_nodes_delimiter(input,"**",text_type=TextType.BOLD)
    result = split_nodes_delimiter(result,"_",text_type=TextType.ITALIC)
    result = split_nodes_delimiter(result,"`",text_type=TextType.CODE)
    result = split_nodes_image(result)
    result = split_nodes_link(result)

    return result