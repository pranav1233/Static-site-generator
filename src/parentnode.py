from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self,tag,children,props=None):
        super().__init__(tag,None,children,props)


    def to_html(self):
        if not self.tag:
            raise ValueError("tags are not provided")
        if not self.children:
            raise ValueError("No children values provided")
        
        st=""
        for items in self.children:
            st += items.to_html()
            
        return f"<{self.tag}{self.props_to_html()}>{st}</{self.tag}>"

            
    def __eq__(self,other):
        return (
            self.tag == other.tag and 
            self.children == other.children and 
            self.props == other.props
        )

    def __repr__(self):
        return (f"ParentNode\n(tag: {self.tag}\nchildren: {self.children}\nprops: {self.props})")