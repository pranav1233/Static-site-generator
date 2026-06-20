class HTMLNode:
    def __init__(self,tag:str=None,value:str=None,children:list=None,props:dict=None):
        self.tag=tag
        self.value=value
        self.children=children
        self.props=props


    def to_html(self):
        raise NotImplementedError
    
    def props_to_html(self):
        st=""
        if self.props:
            for items in self.props:
                st += f' {items}="{self.props[items]}"'
            return st
        return ""

    def __eq__(self, other):
        return (self.tag == other.tag and 
                self.value == other.value and 
                self.children == other.children and 
                self.props == other.props)

    def __repr__(self):
        return (f"HTMLNode\n(tag: {self.tag}\nvalue: {self.value}\nchildren: {self.children}\nprops: {self.props})")
                
