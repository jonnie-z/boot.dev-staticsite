import unittest

from htmlnode import TagType
from leafnode import LeafNode
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode('This is a text node', TextType.BOLD)
        node2 = TextNode('This is a text node', TextType.BOLD)
        self.assertEqual(node, node2)

    def test_ieq_type(self):
        node = TextNode('Wow', TextType.BOLD)
        node2 = TextNode('Whee', TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_ieq_url(self):
        node = TextNode('Wow', TextType.BOLD)
        node2 = TextNode('Whee', TextType.BOLD, 'https://www.dum.com')
        self.assertNotEqual(node, node2)

    def test_to_html_node_raises_exception(self):
        text_node = TextNode(text='test', text_type='TEST')

        self.assertRaises(ValueError, text_node.to_html_node)

    def test_plain_to_html_node(self):
        text_node = TextNode(text='Test text', text_type=TextType.TEXT)
        expected = LeafNode(value='Test text')

        actual = text_node.to_html_node()

        self.assertEqual(expected, actual)

    def test_bold_to_html_node(self):
        text_node = TextNode(text='Test text', text_type=TextType.BOLD)
        expected = LeafNode(tag=TagType.BOLD, value='Test text')

        actual = text_node.to_html_node()

        self.assertEqual(expected, actual)

    def test_italic_to_html_node(self):
        text_node = TextNode(text='Test text', text_type=TextType.ITALIC)
        expected = LeafNode(tag=TagType.ITALIC, value='Test text')

        actual = text_node.to_html_node()

        self.assertEqual(expected, actual)

    def test_code_to_html_node(self):
        text_node = TextNode(text='Test text', text_type=TextType.CODE)
        expected = LeafNode(tag=TagType.CODE, value='Test text')

        actual = text_node.to_html_node()

        self.assertEqual(expected, actual)

    def test_link_to_html_node(self):
        text_node = TextNode(
            text='Test text', text_type=TextType.LINK,
            url='https://www.cnn.com'
        )
        expected = LeafNode(tag=TagType.A, value='Test text', props={
                            'href': 'https://www.cnn.com', })

        actual = text_node.to_html_node()

        self.assertEqual(expected, actual)

    def test_image_to_html_node(self):
        text_node = TextNode(
            text='test', text_type=TextType.IMAGE, url='img/png.jpeg'
        )
        expected = LeafNode(tag=TagType.IMG, value='', props={
                            'src': 'img/png.jpeg', 'alt': 'test', })

        actual = text_node.to_html_node()

        self.assertEqual(expected, actual)


if __name__ == '__main__':
    unittest.main()
