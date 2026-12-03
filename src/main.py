from pydoc import text
# from inline_markdown import *
# from markdown_blocks import *
# from textnode import *
from fileutils import *

def main():
    copy("static", "public")
    generate_pages_recursive("content", "template.html", "public")

if __name__ == "__main__":
    main()