# Split the markdown into blocks (you already have a function for this)
# Loop over each block:

#     Determine the type of block (you already have a function for this)
#     Based on the type of block, create a new HTMLNode with the proper data
#     Assign the proper child HTMLNode objects to the block node.
# I created a shared text_to_children(text) function that works for all block
# types. It takes a string of text and returns a list of HTMLNodes that
# represent the inline markdown using previously created functions
# (think TextNode -> HTMLNode).
#     The "code" block is a bit of a special case: it should not do any inline
# markdown parsing of its children. I didn't use my text_to_children
# function for this block type, I manually made a TextNode and used
# text_node_to_html_node.

# Make all the block nodes children under a single parent HTML node
# (which should just be a div) and return it.
import re

from htmlnode import TagType
from parentnode import ParentNode
from parser import (BlockType, markdown_to_blocks,
                    block_to_blocktype, split_metadata,
                    HEADING_PATTERN, UNORDERED_PATTERN)
from textnode import TextNode, TextType

CODE_BEFORE_PATTERN = '```\n'
CODE_AFTER_PATTERN = '\n```'
SPECIAL_PROCESSING = [BlockType.CODE, BlockType.ORDERED, BlockType.UNORDERED]


def extract_title(markdown: str):
    first_line = markdown.split('\n')[0]
    match = re.findall(r'^#{1} ', first_line)

    if match == []:
        raise ValueError('Error: No header found!')

    return re.sub(r'^#{1} ', '', first_line).strip()


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    root_node = ParentNode(tag=TagType.DIV, children=[])

    # blocks will be parents, others will be children
    for block in blocks:
        block_type = block_to_blocktype(block)

        html_node = None

        match block_type:
            case BlockType.HEADING:
                html_node, block = create_heading_node(block)
            case BlockType.CODE:
                html_node = create_code_node(block)
            case BlockType.QUOTE:
                html_node, block = create_quote_node(block)
            case BlockType.UNORDERED:
                html_node = create_unordered_node(block)
            case BlockType.ORDERED:
                html_node = create_ordered_node(block)
            case BlockType.PARAGRAPH:
                html_node = ParentNode(TagType.P)
            case _:
                raise Exception('Issue creating block node!')

        # block will be the text, use that to create children
        if block_type not in SPECIAL_PROCESSING:
            children_text = split_metadata(block)
            children_nodes = list(
                map(lambda x: x.to_html_node(), children_text))
            html_node.children = children_nodes

        root_node.children.append(html_node)

    return root_node


def create_heading_node(block: str) -> tuple[ParentNode, str]:
    heading_chars = re.findall(HEADING_PATTERN, block)
    heading_num = len(heading_chars[0])
    block = re.sub(HEADING_PATTERN, '', block)

    return ParentNode(TagType[f'H{heading_num}']), block


def create_code_node(block: str) -> ParentNode:
    block = re.sub(CODE_BEFORE_PATTERN, '', block)
    block = re.sub(CODE_AFTER_PATTERN, '', block)
    block = re.sub('\n', '\\n', block)

    pre_node = ParentNode(TagType.PRE)
    code_node = ParentNode(TagType.CODE, [
        TextNode(block, TextType.TEXT).to_html_node()
    ])
    pre_node.children = [code_node]

    return pre_node


def create_quote_node(block: str) -> tuple[ParentNode, str]:
    block = re.sub('> ', '', block)
    block = re.sub('>', '', block)
    return ParentNode(BlockType.QUOTE), block


def create_unordered_node(block: str) -> ParentNode:
    ul_node = ParentNode(TagType.UL, [])
    li_nodes = []
    block_parts = block.split('\n')

    for block_part in block_parts:
        block_part = re.sub(UNORDERED_PATTERN, '', block_part)
        li_node = ParentNode(TagType.LI, [])
        children_text = split_metadata(block_part)
        children_nodes = list(map(lambda x: x.to_html_node(), children_text))
        li_node.children = children_nodes
        li_nodes.append(li_node)

    ul_node.children = li_nodes

    return ul_node


def create_ordered_node(block: str) -> ParentNode:
    ol_node = ParentNode(TagType.OL, [])
    li_nodes = []
    block_parts = block.split('\n')

    for block_part in block_parts:
        block_part = re.sub('^[0-9]+. ', '', block_part)
        li_node = ParentNode(TagType.LI, [])
        children_text = split_metadata(block_part)
        children_nodes = list(map(lambda x: x.to_html_node(), children_text))
        li_node.children = children_nodes
        li_nodes.append(li_node)

    ol_node.children = li_nodes

    return ol_node
