from email.mime import image
import re

from textnode import TextType, TextNode
from htmlnode import LeafNode, ParentNode
from blocktype import BlockType, block_to_blocktype

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    match text_node.text_type:
        case TextType.TEXT:
            return LeafNode(tag = None, value = text_node.text)
        case TextType.BOLD:
            return LeafNode(tag = "b", value = text_node.text)
        case TextType.ITALIC:
            return LeafNode(tag = "i", value = text_node.text)
        case TextType.CODE:
            return LeafNode(tag = "code", value = text_node.text)
        case TextType.LINK:
            return LeafNode(tag = "a", value = text_node.text, props = {"href" : text_node.url})
        case TextType.IMAGE:
            return LeafNode(tag = "img", value="", props = {
                "href": text_node.url,
                "alt": text_node.text
            })

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        else:
            parts = node.text.split(delimiter)
            for i, part in enumerate(parts):
                new_node = None
                if i % 2 != 0:
                    new_node = TextNode(part, text_type)
                else:
                    new_node = TextNode(part, TextType.TEXT)

                if part:
                    new_nodes.append(new_node)
    return new_nodes

# images
IMAGES = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"

# regular links
LINKS = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"

def extract_markdown_images(text: str) -> list[TextNode]:
    # This is a very simple implementation that assumes the markdown image syntax is correct
    # and does not handle edge cases. A more robust implementation would be needed for production use.
    matches = re.findall(IMAGES, text)
    nodes = []
    for alt_text, url in matches:
        nodes.append((alt_text, url))
    return nodes

def extract_markdown_links(text: str) -> list[TextNode]:
    # This is a very simple implementation that assumes the markdown image syntax is correct
    # and does not handle edge cases. A more robust implementation would be needed for production use.
    matches = re.findall(LINKS, text)
    nodes = []
    for text, url in matches:
        nodes.append((text, url))
    return nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        else:
            text = node.text
            images = extract_markdown_images(text)
            if not images:
                new_nodes.append(node)
            else:
                for image in images:
                    # extract the text up to the image and make it TextType.TEXT node
                    text_before_image = text.split(f"![{image[0]}]({image[1]})")[0]
                    # add this as a TextType.TEXT node if it is not empty
                    if text_before_image:
                        new_nodes.append(TextNode(text_before_image, TextType.TEXT))
                    # add the TextType.IMAGE node with the image text and url
                    new_nodes.append(TextNode(image[0], TextType.IMAGE, image[1]))
                    # remove the text before the image and the image text from the originl node text
                    text = text.replace(f"{text_before_image}![{image[0]}]({image[1]})", "")
                    # now go back and do this for the next image if there is any
                if text:
                    new_nodes.append(TextNode(text, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        else:
            text = node.text
            links = extract_markdown_links(text)
            if not links:
                new_nodes.append(node)
            else:
                for link in links:
                    # extract the text up to the link and make it TextType.TEXT node
                    text_before_link = text.split(f"[{link[0]}]({link[1]})")[0]
                    # add this as a TextType.TEXT node if it is not empty
                    if text_before_link:
                        new_nodes.append(TextNode(text_before_link, TextType.TEXT))
                    # add the TextType.LINK node with the link text and url
                    new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))
                    # remove the text before the link and the link text from the original node text
                    text = text.replace(f"{text_before_link}[{link[0]}]({link[1]})", "")
                    # now go back and do this for the next link if there is any
                if text:
                    new_nodes.append(TextNode(text, TextType.TEXT))
    return new_nodes

def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes

def markdown_to_blocks(markdown: str) -> list[str]:
    # Split the markdown into blocks by double newlines
    blocks =markdown.split("\n\n")
    return [block.strip() for block in blocks if block.strip()]

def markdown_to_html_node(markdown: str) -> ParentNode:
    blocks = markdown_to_blocks(markdown)
    html_nodes = []
    for block in blocks:
        block_type = block_to_blocktype(block)
        if block_type == BlockType.PARAGRAPH:
            text_nodes = text_to_textnodes(block)
            html_nodes.append(ParentNode(tag="p", children=[text_node_to_html_node(node) for node in text_nodes]))
        elif block_type == BlockType.HEADING:
            heading_level = len(block) - len(block.lstrip("#"))
            text_nodes = text_to_textnodes(block[heading_level + 1:])
            html_nodes.append(ParentNode(tag=f"h{heading_level}", children=[text_node_to_html_node(node) for node in text_nodes]))
        elif block_type == BlockType.CODE:
            html_nodes.append(ParentNode(tag="pre", children=[LeafNode(tag="code", value=block[4:-3])]))
        elif block_type == BlockType.QUOTE:
            text_nodes = text_to_textnodes(block[1:].strip())
            html_nodes.append(ParentNode(tag="blockquote", children=[text_node_to_html_node(node) for node in text_nodes]))
        elif block_type == BlockType.UNORDERED_LIST:
            list_items = [item.strip() for item in block.split("\n") if item.strip()]
            list_children = []
            for item in list_items:
                if item.startswith("-"):
                    item_text = item[1:].strip()
                    item_text_nodes = text_to_textnodes(item_text)
                    list_children.append(ParentNode(tag="li", children=[text_node_to_html_node(node) for node in item_text_nodes]))
            html_nodes.append(ParentNode(tag="ul", children=list_children))
        elif block_type == BlockType.ORDERED_LIST:
            list_items = [item.strip() for item in block.split("\n") if item.strip()]
            list_children = []
            for item in list_items:
                if re.match(r"^\d+\.", item):
                    item_text = re.sub(r"^\d+\.", "", item).strip()
                    item_text_nodes = text_to_textnodes(item_text)
                    list_children.append(ParentNode(tag="li", children=[text_node_to_html_node(node) for node in item_text_nodes]))
            html_nodes.append(ParentNode(tag="ol", children=list_children))

    return ParentNode(tag="div", children=html_nodes)