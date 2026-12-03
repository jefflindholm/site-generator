import unittest
from textnode import TextNode, TextType
from helpers import text_node_to_html_node

def has_key_value(my_dict, key, value):
    return my_dict.get(key) == value


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_url(self):
        node = TextNode("This is a text node", TextType.BOLD, "htts://google.com")
        node2 = TextNode("This is a text node", TextType.BOLD, "htts://google.com")
        self.assertEqual(node, node2)

    def test_not_eq_url(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD, "htts://google.com")
        self.assertNotEqual(node, node2)

    def test_not_eq_type(self):
        node = TextNode("This is a text node", TextType.LINK, "htts://google.com")
        node2 = TextNode("This is a text node", TextType.BOLD, "htts://google.com")
        self.assertNotEqual(node, node2)

    def test_not_eq_text(self):
        node = TextNode("This is a text node1", TextType.BOLD, "htts://google.com")
        node2 = TextNode("This is a text node", TextType.BOLD, "htts://google.com")
        self.assertNotEqual(node, node2)

if __name__ == "__main__":
    unittest.main()