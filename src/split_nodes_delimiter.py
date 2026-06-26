from textnode import TextNode,TextType


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_node =[]

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_node.append(node)
            continue
        elif delimiter != "`" and delimiter !="**" and delimiter != "_":
            raise Exception("Given delimiter is invalid")
        
        else:
            parts = node.text.split(delimiter)

            if len(parts) % 2 == 0:
                raise Exception("Invalid markdown: not able to split appropriately")

            for i,part in enumerate(parts):
                if part =="":
                    continue
                elif i%2 == 0:
                    new_node.append(TextNode(text=part,text_type=TextType.TEXT))
                else:
                    new_node.append(TextNode(text=part,text_type=text_type))

    return new_node