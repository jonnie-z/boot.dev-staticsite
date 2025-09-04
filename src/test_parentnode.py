import unittest

from htmlnode import TagType, HtmlNode
from leafnode import LeafNode
from parentnode import ParentNode


class TestParentNode(unittest.TestCase):
    def test_parentnode_is_htmlnode(self):
        self.assertTrue(issubclass(ParentNode, HtmlNode))

    def test_parentnode_should_not_have_value(self):
        node = ParentNode()

        has_tag = hasattr(node, 'tag')
        has_value = hasattr(node, 'value')
        has_children = hasattr(node, 'children')
        has_props = hasattr(node, 'props')

        self.assertTrue(has_tag)
        self.assertFalse(has_value)
        self.assertTrue(has_children)
        self.assertTrue(has_props)

    def test_parentnode_tag_is_not_none(self):
        node = ParentNode(children=[HtmlNode()])

        self.assertRaises(ValueError, node.to_html)

    def test_parentnode_children_have_value(self):
        node = ParentNode(tag=TagType.P)

        self.assertRaises(ValueError, node.to_html)

    def test_parentnode_to_html_returns_valid_string(self):
        self.maxDiff = None
        node = ParentNode(
            tag=TagType.DIV,
            children=[
                ParentNode(
                    tag=TagType.P,
                    children=[
                        LeafNode(value='Picard implicitly trusted you.'),
                    ]
                ),
                ParentNode(
                    tag=TagType.DIV,
                    children=[
                        LeafNode(
                            tag=TagType.A, value='Click Here!', props={
                                'href': 'https://www.cnn.com'
                            }
                        )
                    ]
                )
            ],
            props={'class': 'main'}
        )

        expected = '<div class="main"><p>Picard implicitly trusted you.</p>' \
            '<div><a href="https://www.cnn.com">Click Here!</a></div></div>'

        actual = node.to_html()

        self.assertEqual(expected, actual)
