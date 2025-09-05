from htmlnode import TagType, HtmlNode


class LeafNode(HtmlNode):
    def __init__(
            self,
            tag: TagType = None,
            value: str = None,
            props: dict = None
    ):
        super().__init__(tag=tag, value=value, props=props)
        delattr(self, 'children')

    def to_html(self):
        if self.value is None:
            raise ValueError('invalid HTML: no value')
        if self.tag is None:
            return self.value

        output = f'<{self.tag.value}'

        output += self.props_to_html()

        output += ' /' if self.tag == TagType.IMG else ''

        output += f'>{self.value}'

        output += f'</{self.tag.value}>' if self.tag != TagType.IMG else ''

        return output

    def __eq__(self, other):
        return (
            self.tag == other.tag
            and self.value == other.value
            and self.props == other.props
        )
