import unittest

from markdowntohtml import markdown_to_html_node, extract_title


class TestMarkdownToHtml(unittest.TestCase):
    def test_paragraphs(self):
        markdown = '''
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

'''
        expected = '<div><p>This is <b>bolded</b> paragraph<br />text ' \
            'in a p<br />tag here</p><p>This is another paragraph with ' \
            '<i>italic</i> text and <code>code</code> here</p></div>'

        actual = markdown_to_html_node(markdown).to_html()

        self.assertEqual(expected, actual)

    def test_images(self):
        markdown = '''this is a paragraph
![image!!](https://www.image.com/image.image)
with an image
'''
        expected = '<div><p>this is a paragraph<br />' \
            '<img src="https://www.image.com/image.image" ' \
            'alt="image!!"></img><br />'\
            'with an image</p></div>'

        actual = markdown_to_html_node(markdown).to_html()

        self.assertEqual(expected, actual)

    def test_heading(self):
        markdown = '## THIS IS IMPO\'TANT'
        expected = '<div><h2>THIS IS IMPO\'TANT</h2></div>'

        actual = markdown_to_html_node(markdown).to_html()

        self.assertEqual(expected, actual)

    def test_code_block(self):
        markdown = '''```
wow this **cool** text is so cool
it gets _no_ formatting
```'''
        expected = '<div><pre><code>wow this **cool** text is so cool\n'\
            'it gets _no_ formatting</code></pre></div>'

        actual = markdown_to_html_node(markdown).to_html()

        self.assertEqual(expected, actual)

    def test_quote(self):
        markdown = '> hey if I quote someone else that makes me cool, right?'
        expected = '<div><blockquote>hey if I quote someone else that makes ' \
            'me cool, right?</blockquote></div>'

        actual = markdown_to_html_node(markdown).to_html()

        self.assertEqual(expected, actual)

    def test_unordered(self):
        markdown = '- dis r first item\n- dis r second item'
        expected = '<div><ul><li>dis r first item</li>' \
            '<li>dis r second item</li></ul></div>'

        actual = markdown_to_html_node(markdown).to_html()

        self.assertEqual(expected, actual)

    def test_ordered(self):
        markdown = '1. dis r first item\n2. dis r second item'
        expected = '<div><ol><li>dis r first item</li>' \
            '<li>dis r second item</li></ol></div>'

        actual = markdown_to_html_node(markdown).to_html()

        self.assertEqual(expected, actual)

    def test_extract_title(self):
        markdown = '# Dis is title of page!!!\nDis r not!!'
        expected = 'Dis is title of page!!!'

        actual = extract_title(markdown)

        self.assertEqual(expected, actual)

    def test_extract_title_should_raise_error(self):
        markdown = 'lololol fooled you!!!1!'

        with self.assertRaises(ValueError):
            extract_title(markdown)


if __name__ == '__main__':
    unittest.main()
