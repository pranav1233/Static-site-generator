import unittest
from htmlnode import HTMLNode

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        hnode = HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",})
        hnode2 = HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",})
        self.assertEqual(hnode, hnode2)

    def test_props_not_eq(self):
        hnode3=HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com",})
        hnode4 = HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",})
        self.assertNotEqual(hnode3, hnode4)

    def test_tag_not_eq(self):
        hnode5 = HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",})
        hnode6 = HTMLNode(tag="this is not the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",})
        self.assertNotEqual(hnode5,hnode6)

    def test_children_eq(self):
        hnode7 = HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","not","list"],props={"href": "https://www.google.com","target": "_blank",})
        hnode8 = HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",})
        self.assertNotEqual(hnode7,hnode8)

    def test_val_not_eq(self):
        hnode9 = HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",})
        hnode10 = HTMLNode(tag="this is the tag",value="this is not value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",})
        self.assertNotEqual(hnode9,hnode10)

    def test_propstohtml_eq(self):
        pth = HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",}).props_to_html()
        pth2 = HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",}).props_to_html()
        self.assertEqual(pth,pth2)

    def test_propstohtml_not_eq(self):
        pth3 = HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank",}).props_to_html()
        pth4 = HTMLNode(tag="this is the tag",value="this is the value",children=["this","is","a","list"],props={"href": "https://www.google.com","target": "_blank", "isTrue":"False"}).props_to_html()
        self.assertNotEqual(pth3,pth4)

if __name__ == "__main__":
    unittest.main()