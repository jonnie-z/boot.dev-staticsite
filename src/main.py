from textnode import TextNode
from textnode import TextType

def main():
    t_1 = TextNode('a', TextType.LINK, 'https://jdomain.jonniez.com')
    t_2 = TextNode('a', TextType.LINK, 'https://jdomain.jonniez.com')

    print(t_1)

main()
