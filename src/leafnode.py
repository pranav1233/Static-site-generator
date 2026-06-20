from htmlnode import HTMLNode

class LeafNode(HTMLNode):
    def __init__(self,tag,value,props=None):
        super().__init__(tag,value,None,props)

    def to_html(self):
        if not self.value:
            raise ValueError
        if not self.tag:
            return self.value
        if self.tag == "a":
            pth=self.props_to_html()

            return (f'<{self.tag}{pth}>{self.value}</{self.tag}>')    
        return (f"<{self.tag}>{self.value}</{self.tag}>")
    

    def __eq__(self,other):
        return (
            self.tag == other.tag and 
            self.value == other.value and 
            self.props == other.props
        )

    def __repr__(self):
        return (f"LeafNode\n(tag: {self.tag}\nvalue: {self.value}\nprops: {self.props})")
        