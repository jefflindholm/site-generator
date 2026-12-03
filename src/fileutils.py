import os
import shutil

from markdown_blocks import markdown_to_html_node
from inline_markdown import extract_title

def copy(from_path: str, to_path: str) -> None:

    # delete all files in to_path use shutil.rmtree(to_path) and then os.makedirs(to_path)
    if os.path.exists(to_path):
        shutil.rmtree(to_path)
    os.makedirs(to_path)

    # copy all files from from_path to to_path using shutil.copy for each file
    for root, dirs, files in os.walk(from_path):
        for file in files:
            from_file = os.path.join(root, file)
            to_file = os.path.join(to_path, os.path.relpath(from_file, from_path))
            to_dir = os.path.dirname(to_file)
            if not os.path.exists(to_dir):
                os.makedirs(to_dir)
            shutil.copy(from_file, to_file) 
        for dir in dirs:
            from_dir = os.path.join(root, dir)
            to_dir = os.path.join(to_path, os.path.relpath(from_dir, from_path))
            if not os.path.exists(to_dir):
                os.makedirs(to_dir)
            copy(from_dir, to_dir)
    # recursively copy all files from from_path to to_path


def write_file(path: str, content: str) -> None:
    to_dir = os.path.dirname(path)
    if not os.path.exists(to_dir):
        os.makedirs(to_dir)
    with open(path, "w") as f:
        f.write(content)


def read_file(path: str) -> str:
    with open(path, "r") as f:
        return f.read()
    
def generate_page(from_path: str, template_path: str, dest_path: str, base_path: str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using template {template_path}")

    markdown = read_file(from_path)
    html = read_file(template_path)
    markdown_html = markdown_to_html_node(markdown)
    title = extract_title(markdown)
    html = html.replace("{{ Content }}", markdown_html.to_html())
    html = html.replace("{{ Title }}", title)
    html = html.replace('href="/', f'href="{base_path}')
    html = html.replace('src="/', f'src="{base_path}')
    write_file(dest_path, html)

def generate_pages_recursive(content_path: str, template_path: str, dest_path: str, base_path: str) -> None:
    for root, dirs, files in os.walk(content_path):
        for file in files:
            if file.endswith(".md"):
                from_file = os.path.join(root, file)
                to_file = os.path.join(dest_path, os.path.relpath(from_file, content_path))
                to_file = to_file.replace(".md", ".html")
                generate_page(from_file, template_path, to_file, base_path)
        for dir in dirs:
            from_dir = os.path.join(root, dir)
            to_dir = os.path.join(dest_path, os.path.relpath(from_dir, content_path))
            if not os.path.exists(to_dir):
                os.makedirs(to_dir)
            generate_pages_recursive(from_dir, template_path, to_dir, base_path)
