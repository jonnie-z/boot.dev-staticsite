import unittest
from htmlnode import TagType, HtmlNode
from leafnode import LeafNode
from parentnode import ParentNode


class TestHtmlNode(unittest.TestCase):
    def test_nodes_can_be_empty(self):
        expected = HtmlNode(tag=None)
        actual = HtmlNode()
        self.assertEqual(actual, expected, 'HtmlNodes should be nullable')

    def test_valid_tag_types(self):
        node = HtmlNode(tag=TagType.P)
        node = HtmlNode(tag=TagType.A)
        node = HtmlNode(tag=TagType.H1)
        node = HtmlNode(tag=TagType.DIV)
        node = HtmlNode(tag=TagType.BOLD)
        node = HtmlNode(tag=TagType.ITALIC)
        self.assertIsInstance(node, HtmlNode)

    def test_valid_attr(self):
        node = HtmlNode(tag=TagType.P, value='paragraph',
                        children=HtmlNode(), props={})
        self.assertIsInstance(node, HtmlNode)

    def test_to_html_is_abstract(self):
        node = HtmlNode()

        self.assertRaises(NotImplementedError, node.to_html)

    def test_props_to_html(self):
        node = HtmlNode(tag=TagType.A, value='link',
                        children=None,
                        props={
                            'href': 'https://www.cnn.com',
                            'target': '_blank',
                        })
        expected = ' href="https://www.cnn.com" target="_blank"'

        actual = node.props_to_html()

        self.assertEqual(expected, actual)

    def test_repr_method_with_nones(self):
        node = HtmlNode()
        expected = '''HtmlNode():
 -> No Tag
 -> No Value
 -> No Children
 -> No Props
'''

        actual = node.__repr__()

        self.assertEqual(expected, actual)

    def test_repr_method_with_full_node(self):
        node = HtmlNode(
            tag=TagType.P,
            value='Here\'s some nice text.',
            children=[
                LeafNode(value='test'),
                ParentNode(children=[
                         LeafNode()], props={'style': 'color:red;'}),
            ],
            props={
                'class': 'quote',
                'style': 'color:red;',
            }
        )
        expected = '''HtmlNode():
 -> Tag: p
 -> Value: Here's some nice text.
 -> Children:
    -> LeafNode(
        No Tag,
        value=test,
        No Children,
        No Props,
    )
    -> ParentNode(
        No Tag,
        No Value,
        children=1,
        props={'style': 'color:red;'},
    )
 -> Props:
    -> class: 'quote'
    -> style: 'color:red;'
'''

        actual = node.__repr__()

        self.assertEqual(expected, actual)


if __name__ == '__main__':
    unittest.main()
