from enum import Enum

from htmlnode import TagType
from leafnode import LeafNode


class TextType(Enum):
    TEXT = 'plain text'
    BOLD = 'bold text'
    ITALIC = 'italic text'
    CODE = 'code'
    LINK = 'link'
    IMAGE = 'image'


class TextNode():
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def to_html_node(self):
        match self.text_type:
            case TextType.TEXT:
                return LeafNode(value=self.text)
            case TextType.BOLD:
                return LeafNode(tag=TagType.BOLD, value=self.text)
            case TextType.ITALIC:
                return LeafNode(tag=TagType.ITALIC, value=self.text)
            case TextType.CODE:
                return LeafNode(tag=TagType.CODE, value=self.text)
            case TextType.LINK:
                return LeafNode(
                    tag=TagType.A, value=self.text, props={'href': self.url, }
                )
            case TextType.IMAGE:
                return LeafNode(tag=TagType.IMG, value='', props={
                    'src': self.url,
                    'alt': self.text,
                })
            case _:
                raise ValueError("Invalid type!")

    def __eq__(self, other):
        return (
            self.text == other.text
            and self.text_type == other.text_type
            and self.url == other.url
        )

    def __repr__(self):
        return f'TextNode(\'{self.text}\', ' \
            f'{self.text_type.value}, \'{self.url})\''
