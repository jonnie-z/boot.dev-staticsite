import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)


    def test_ieq_type(self):
        node = TextNode("Wow", TextType.BOLD)
        node2 = TextNode("Whee", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    
    def test_ieq_url(self):
        node = TextNode("Wow", TextType.BOLD)
        node2 = TextNode("Whee", TextType.BOLD, "https://www.dum.com")
        self.assertNotEqual(node, node2)

if __name__ == "__main__":
    unittest.main()
