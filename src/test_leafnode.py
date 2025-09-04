import unittest

from htmlnode import TagType, HtmlNode
from leafnode import LeafNode


class TestLeafNode(unittest.TestCase):
    def test_leafnode_is_htmlnode(self):
        self.assertTrue(issubclass(LeafNode, HtmlNode))

    def test_leafnode_should_not_have_children(self):
        node = LeafNode()

        has_tag = hasattr(node, 'tag')
        has_value = hasattr(node, 'value')
        has_children = hasattr(node, 'children')
        has_props = hasattr(node, 'props')

        self.assertTrue(has_tag)
        self.assertTrue(has_value)
        self.assertFalse(has_children)
        self.assertTrue(has_props)

    def test_leafnode_to_html_no_tag(self):
        node = LeafNode(
            value='Click Here!'
        )
        expected = 'Click Here!'

        actual = node.to_html()

        self.assertEqual(expected, actual)

    def test_leafnode_to_html_with_tag(self):
        node = LeafNode(
            tag=TagType.A,
            value='Click Here!',
            props={'href': 'https://www.example.com', 'target': '_blank', }
        )
        expected = '<a href="https://www.example.com" ' \
            'target="_blank">Click Here!</a>'

        actual = node.to_html()

        self.assertEqual(expected, actual)


if __name__ == '__main__':
    unittest.main()
