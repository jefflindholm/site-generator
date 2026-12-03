from pydoc import text

from textnode import TextNode, TextType
from helpers import *

def main():
    nodes = [
    TextNode("This is text with a ", TextType.TEXT, None), 
    TextNode("code block", TextType.CODE, None), 
    TextNode(" and bold **word**", TextType.TEXT, None)
    ]
    # node = TextNode("This is text with a `code block` word", TextType.TEXT)
    new_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    # print(new_nodes)

    text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
    # print(extract_markdown_links(text))
    #[TextNode(to boot dev, TextType.LINK, https://www.boot.dev), TextNode(to youtube, TextType.LINK, https://www.youtube.com/@bootdotdev)]

    text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
    # print(extract_markdown_images(text))
    #[TextNode(rick roll, TextType.IMAGE, https://i.imgur.com/aKaOqIh.gif), TextNode(obi wan, TextType.IMAGE, https://i.imgur.com/fJRm4Vk.jpeg)]

    matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
    # print(matches)

    node = TextNode(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
        TextType.TEXT,
    )
    new_nodes = split_nodes_image([node])
    # print(new_nodes)

    node = TextNode(
        "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
        TextType.TEXT,
    )
    new_nodes = split_nodes_link([node])
    # print(new_nodes)

    node = TextNode(
        """This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) 
        and a link [to boot dev](https://www.boot.dev) with another image 
        ![second image](https://i.imgur.com/3elNhQu.png) and a second link 
        [to youtube](https://www.youtube.com/@bootdotdev)""",
        TextType.TEXT,
    )
    new_nodes = split_nodes_link([node])
    new_nodes = split_nodes_image(new_nodes)
    # print(new_nodes)

    text = 'This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)'
    nodes = text_to_textnodes(text)
    # print(nodes)

    md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

    node = markdown_to_html_node(md)
    html = node.to_html()
    print(html)
    print("________________")
    print("<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>")

    print("****************")

    md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

    node = markdown_to_html_node(md)
    html = node.to_html()
    print(html)
    print("________________")
    print("<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>")


if __name__ == "__main__":
    main()