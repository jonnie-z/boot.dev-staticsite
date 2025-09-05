import unittest

from textnode import TextNode, TextType
from parser import (BlockType, split_nodes_delimiter, extract_images,
                    extract_links, split_nodes, split_metadata,
                    markdown_to_blocks, block_to_blocktype)


class TestParser(unittest.TestCase):
    def test_split_bold_text(self):
        old_nodes = [
            TextNode('If I **am** crazy it wouldn\'t matter anyway.',
                     TextType.TEXT),
            TextNode('Like **hell** it\'s **not**.', TextType.TEXT)
        ]
        delimiter = '**'
        text_type = TextType.BOLD
        expected = [
            TextNode('If I ', TextType.TEXT),
            TextNode('am', TextType.BOLD),
            TextNode(' crazy it wouldn\'t matter anyway.', TextType.TEXT),
            TextNode('Like ', TextType.TEXT),
            TextNode('hell', TextType.BOLD),
            TextNode(' it\'s ', TextType.TEXT),
            TextNode('not', TextType.BOLD),
            TextNode('.', TextType.TEXT),
        ]

        actual = split_nodes_delimiter(old_nodes, delimiter, text_type)

        self.assertListEqual(expected, actual)

    def test_split_italic_text_at_end(self):
        old_nodes = [
            TextNode('Who do you think you _are_',
                     TextType.TEXT),
        ]
        delimiter = '_'
        text_type = TextType.ITALIC
        expected = [
            TextNode('Who do you think you ', TextType.TEXT),
            TextNode('are', TextType.ITALIC),
        ]

        actual = split_nodes_delimiter(old_nodes, delimiter, text_type)

        self.assertListEqual(expected, actual)

    def test_extract_images(self):
        image = '![hot guy](https://www.hotguy.com/wow.png)'

        expected = [('hot guy', 'https://www.hotguy.com/wow.png')]

        actual = extract_images(image)

        self.assertEqual(expected, actual)

    def test_extract_links(self):
        image = '[hot guy land](https://www.hotguy.com/)'

        expected = [('hot guy land', 'https://www.hotguy.com/')]

        actual = extract_links(image)

        self.assertEqual(expected, actual)

    def test_split_nodes_image(self):
        nodes = [
            TextNode(
                'This img ![super img](https://www.cnn.com/jpeg.png) is the '
                'best img. But this one '
                '![duper img](https://www.dev.com/pormkin.jpg)'
                ' is even better.', TextType.TEXT)
        ]

        expected = [
            TextNode('This img ', TextType.TEXT),
            TextNode('super img', TextType.IMAGE,
                     'https://www.cnn.com/jpeg.png'),
            TextNode(' is the best img. But this one ', TextType.TEXT),
            TextNode('duper img', TextType.IMAGE,
                     'https://www.dev.com/pormkin.jpg'),
            TextNode(' is even better.', TextType.TEXT),
        ]

        actual = split_nodes(nodes, 'image')

        self.assertEqual(expected, actual)

    def test_split_nodes_link(self):
        nodes = [
            TextNode(
                'This site [super site](https://www.cnn.com/) is the '
                'best site. But this one '
                '[duper site](https://www.dev.com/)'
                ' is even better.', TextType.TEXT)
        ]

        expected = [
            TextNode('This site ', TextType.TEXT),
            TextNode('super site', TextType.LINK,
                     'https://www.cnn.com/'),
            TextNode(' is the best site. But this one ', TextType.TEXT),
            TextNode('duper site', TextType.LINK,
                     'https://www.dev.com/'),
            TextNode(' is even better.', TextType.TEXT),
        ]

        actual = split_nodes(nodes, 'link')

        self.assertEqual(expected, actual)

    def test_parser(self):
        text_to_split = 'This is **text** with an _italic_ word' \
            ' and a `code block` and a ' \
            '![totally not sus image](https://www.sus.com/sus.sus) ' \
            'and a [link](https://www.dev.com)'

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and a ", TextType.TEXT),
            TextNode("totally not sus image", TextType.IMAGE,
                     "https://www.sus.com/sus.sus"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://www.dev.com"),
        ]

        actual = split_metadata(text_to_split)

        self.assertEqual(expected, actual)

    def test_markdown_to_blocks(self):
        string_to_split = '''# This is a heading


This is a paragraph of text.
It has some **bold** and _italic_ words inside of it.



- This is the first list item in a list block
- This is a list item
- This is another list item'''

        expected = [
            '# This is a heading',
            'This is a paragraph of text.\nIt has some **bold** '
            'and _italic_ words inside of it.',
            '- This is the first list item in a list block\n'
            '- This is a list item\n'
            '- This is another list item'
        ]

        actual = markdown_to_blocks(string_to_split)

        self.assertEqual(expected, actual)

    def test_heading_to_blocktype(self):
        blocks = [
            '# heading1',
            '## heading2',
            '### heading3',
            '#### heading4',
            '##### heading5',
            '###### heading6',
        ]
        expected = [BlockType.HEADING for _ in range(6)]

        actual = []

        for block in blocks:
            actual.append(block_to_blocktype(block))

        self.assertListEqual(expected, actual)

    def test_code_to_blocktype(self):
        block = '```I r some code, yo```'
        expected = BlockType.CODE

        actual = block_to_blocktype(block)

        self.assertEqual(expected, actual)

    def test_quote_to_blocktype(self):
        block = '> I r a quote, yo'
        expected = BlockType.QUOTE

        actual = block_to_blocktype(block)

        self.assertEqual(expected, actual)

    def test_unordered_to_blocktype(self):
        block = '- I r a list item, yo\n- I r also a list item'
        expected = BlockType.UNORDERED

        actual = block_to_blocktype(block)

        self.assertEqual(expected, actual)

    def test_ordered_to_blocktype(self):
        block = '1. I r a list item, yo\n2. I r also a list item'
        expected = BlockType.ORDERED

        actual = block_to_blocktype(block)

        self.assertEqual(expected, actual)

    def test_paragraph_to_blocktype(self):
        block = 'I\'m just a lowly ordinary **PARAGRAPH**.'
        expected = BlockType.PARAGRAPH

        actual = block_to_blocktype(block)

        self.assertEqual(expected, actual)


if __name__ == '__main__':
    unittest.main()
