from htmlnode import TagType, HtmlNode
from leafnode import LeafNode


class ParentNode(HtmlNode):
    def __init__(
            self,
            tag: TagType = None,
            children: list[LeafNode] = None,
            props: dict = None
    ):
        super().__init__(tag=tag, children=children, props=props)
        delattr(self, 'value')

    def to_html(self):
        if self.tag is None:
            raise ValueError('ParentNode must have a TagType.')

        if self.children is None:
            raise ValueError(
                f'ParentNode must have Children. ({self.tag.value})'
            )

        output = ''

        output += f'<{self.tag.value}{self.props_to_html()}>'

        for child in self.children:
            output += child.to_html()

        output += f'</{self.tag.value}>'

        return output

    def __eq__(self, other):
        return (
            self.tag == other.tag
            and self.children == other.children
            and self.props == other.props
        )
