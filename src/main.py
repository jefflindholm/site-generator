import sys
from pydoc import text
# from inline_markdown import *
# from markdown_blocks import *
# from textnode import *
from fileutils import *

def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    copy("static", "public")
    generate_pages_recursive("content", "template.html", "docs", basepath)

if __name__ == "__main__":
    main()