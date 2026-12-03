import unittest
from blocktype import BlockType, block_to_blocktype

class TestBlockType(unittest.TestCase):

    def test_block_to_blocktype_function(self):
        self.assertEqual(block_to_blocktype("This is a paragraph"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_blocktype("# This is a heading"), BlockType.HEADING)
        self.assertEqual(block_to_blocktype("```This is a code block```"), BlockType.CODE)
        self.assertEqual(block_to_blocktype("> This is a quote"), BlockType.QUOTE)
        self.assertEqual(block_to_blocktype("- This is an unordered list item"), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_blocktype("1. This is an ordered list item"), BlockType.ORDERED_LIST)
        self.assertEqual(block_to_blocktype("#This is a paragraph NOT a heading"), BlockType.PARAGRAPH)
