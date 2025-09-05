import re

from enum import Enum
from textnode import TextNode, TextType


HEADING_PATTERN = r'^(#{1,6}) '
QUOTE_PATTERN = r'^>{1} '
UNORDERED_PATTERN = r'^-{1} '
IMAGE_PATTERN = r'!\[([^\[\]]*)\]\(([^\(\)]*)\)'
LINK_PATTERN = r'(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)'
SPLIT_DELIM = '!</>!'


class Delimiter(Enum):
    BOLD = '**'
    ITALIC = '_'
    CODE = '`'


class BlockType(Enum):
    HEADING = 'h'
    CODE = 'code'
    QUOTE = 'blockquote'
    UNORDERED = 'unordered_list'
    ORDERED = 'ordered_list'
    PARAGRAPH = 'p'


def block_to_blocktype(text):
    # HEADING
    matches = re.findall(HEADING_PATTERN, text)
    if len(matches) > 0:
        return BlockType.HEADING

    # CODE
    pattern = r'```'
    matches = re.findall(pattern, text)
    if len(matches) > 0:
        return BlockType.CODE

    # QUOTE
    matches = re.findall(QUOTE_PATTERN, text)
    if len(matches) > 0:
        return BlockType.QUOTE

    # UNORDERED
    matches = re.findall(UNORDERED_PATTERN, text)
    if len(matches) > 0:
        return BlockType.UNORDERED

    # ORDERED
    pattern = r'^1. '
    matches = re.findall(pattern, text)
    if len(matches) > 0:
        return BlockType.ORDERED

    return BlockType.PARAGRAPH


def markdown_to_blocks(text) -> list[str]:
    split_text = text.split('\n\n')

    stripped_text = list(filter(lambda x: x != '', map(str.strip, split_text)))

    return stripped_text


def split_metadata(text) -> list[TextNode]:
    node_to_split = TextNode(text, TextType.TEXT)

    # ADD BR
    br = add_line_breaks([node_to_split])
    # BOLD
    bold = split_nodes_delimiter(
        br, Delimiter.BOLD.value, TextType.BOLD
    )
    # ITALIC
    italic = split_nodes_delimiter(
        bold, Delimiter.ITALIC.value, TextType.ITALIC
    )
    # CODE
    code = split_nodes_delimiter(
        italic, Delimiter.CODE.value, TextType.CODE
    )
    # IMAGE
    image = split_nodes(code, 'image')
    # LINK
    link = split_nodes(image, 'link')

    return link


def add_line_breaks(old_nodes: list[TextNode]) -> list[TextNode]:
    result_nodes = []

    for node in old_nodes:
        if '\n' in node.text:
            node.text = node.text.replace('\n', '<br />')

        result_nodes.append(node)

    return result_nodes


def split_nodes_delimiter(old_nodes: list[TextNode],
                          delimiter: str,
                          text_type: TextType) -> list[TextNode]:
    result_nodes = []

    for node in old_nodes:
        # TODO: need test for this!
        if delimiter not in node.text:
            result_nodes.append(node)
        else:
            split_text = node.text.split(delimiter)

            if len(split_text) % 2 == 0:
                raise ValueError(
                    "Missing closing markdown formatting delimiter!")

            split_text = [item for item in split_text if item != '']
            if len(split_text) == 1:
                result_nodes.append(TextNode(split_text[0], text_type))
            else:
                i = 1
                for split in split_text:
                    if split != '':
                        if i % 2 != 0:
                            result_nodes.append(TextNode(split, TextType.TEXT))
                        if i % 2 == 0:
                            result_nodes.append(TextNode(split, text_type))

                        i += 1

    return result_nodes


def extract_images(text: str) -> list[tuple]:
    return re.findall(IMAGE_PATTERN, text)


def extract_links(text: str) -> list[tuple]:
    return re.findall(LINK_PATTERN, text)


def split_nodes(old_nodes: list[TextNode], type: str) -> list[TextNode]:
    result_nodes = []
    pattern = IMAGE_PATTERN if type == 'image' else LINK_PATTERN
    text_type = TextType.IMAGE if type == 'image' else TextType.LINK
    extract_func = extract_images if type == 'image' else extract_links

    for node in old_nodes:
        extraction = extract_func(node.text)

        # TODO: need test for this!
        if len(extraction) == 0:
            result_nodes.append(node)
        else:
            text_with_delimiters = re.sub(pattern, SPLIT_DELIM, node.text)

            split_text = text_with_delimiters.split(SPLIT_DELIM)

            i = 0

            # TODO: test if only img!
            split_text = [item for item in split_text if item != '']
            if split_text == []:
                img = extraction[0]
                result_nodes.append(
                    TextNode(img[0], text_type, img[1])
                )
            else:
                for split in split_text:
                    if split != '':
                        result_nodes.append(TextNode(split, TextType.TEXT))
                        if i < len(extraction):
                            img = extraction[i]
                            result_nodes.append(
                                TextNode(
                                    img[0],
                                    text_type, img[1]
                                )
                            )

                        i += 1

    return result_nodes
