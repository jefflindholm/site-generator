from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_blocktype(block) -> BlockType:
    if block:
        heading_hashes = len(block) - len(block.lstrip("#"))
        if 1 <= heading_hashes <= 6 and len(block) > heading_hashes and block[heading_hashes] == " ":
            return BlockType.HEADING
    if block and block.startswith("```"):
        return BlockType.CODE
    elif block and block.startswith(">"):
        return BlockType.QUOTE
    elif block and block.startswith("-"):
        return BlockType.UNORDERED_LIST
    elif len(block) >= 2 and block[0].isdigit() and block[1] == ".":
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH
