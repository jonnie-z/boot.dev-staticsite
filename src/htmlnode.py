from enum import Enum


class TagType(Enum):
    A = 'a'
    BOLD = 'b'
    CODE = 'code'
    DIV = 'div'
    H1 = 'h1'
    H2 = 'h2'
    H3 = 'h3'
    H4 = 'h4'
    H5 = 'h5'
    H6 = 'h6'
    IMG = 'img'
    ITALIC = 'i'
    LI = 'li'
    OL = 'ol'
    P = 'p'
    PRE = 'pre'
    UL = 'ul'


class HtmlNode():
    def __init__(
            self,
            tag: TagType = None,
            value: str = None,
            children: list['HtmlNode'] = None,
            props: dict = None
    ):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError(
            'Function is abstract. Function should be overridden by children.')

    def props_to_html(self):
        output_string = ''

        if self.props is not None:
            for prop in self.props:
                output_string += f' {prop}="{self.props[prop]}"'

        return output_string

    def __eq__(self, other):
        return (
            self.tag == other.tag,
            self.value == other.value,
            self.children == other.children,
            self.props == other.props
        )

    def __repr__(self):
        output = f'{self.__class__.__name__}():\n'

        if self.tag is None:
            output += ' -> No Tag\n'
        else:
            output += f' -> Tag: {self.tag.value}\n'

        if hasattr(self, 'value'):
            if self.value is None:
                output += ' -> No Value\n'
            else:
                output += f' -> Value: {self.value}\n'

        if hasattr(self, 'children'):
            if self.children is None:
                output += ' -> No Children\n'
            else:
                output += ' -> Children:\n'

                for child in self.children:
                    if isinstance(child, HtmlNode):
                        child_str = []
                        child_str.append(
                            f'    -> {child.__class__.__name__}(\n')

                        if child.tag is not None:
                            child_str.append(
                                f'        tag={child.tag.value},\n')
                        else:
                            child_str.append('        No Tag,\n')

                        if hasattr(child, 'value') and child.value is not None:
                            child_str.append(f'        value={child.value},\n')
                        else:
                            child_str.append('        No Value,\n')

                        if (hasattr(child, 'children')
                                and child.children is not None):
                            child_str.append(
                                f'        children={len(child.children)},\n')
                        else:
                            child_str.append('        No Children,\n')

                        if child.props is not None:
                            child_str.append(f'        props={child.props},\n')
                        else:
                            child_str.append('        No Props,\n')

                        child_str.append('    )\n')

                        output += "".join(child_str)

        if self.props is None:
            output += ' -> No Props\n'
        else:
            output += ' -> Props:\n'

            for prop in self.props:
                output += f'    -> {prop}: \'{self.props[prop]}\'\n'

        return output
