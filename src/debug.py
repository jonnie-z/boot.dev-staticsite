from htmlnode import TagType
from leafnode import LeafNode
from parentnode import ParentNode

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

print(node)

