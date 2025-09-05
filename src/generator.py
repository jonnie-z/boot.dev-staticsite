import re
import os
from pathlib import Path

from markdowntohtml import markdown_to_html_node, extract_title


TEMPLATE_FILE = './template.html'


def generate_page(
        from_file: str, template_path: str, dest_file: str, basepath: str
):
    print(
        f'Generating page from {from_file} to'
        f'{dest_file} using {template_path}'
    )

    from_path = Path(from_file)
    dest_path = Path(dest_file)

    from_path.parent.mkdir(parents=True, exist_ok=True)

    with open(from_path, 'r') as file:
        markdown = file.read()

    with open(template_path, 'r') as file:
        template = file.read()

    markdown_html = markdown_to_html_node(markdown).to_html()

    title = extract_title(markdown)

    html_page = re.sub('{{ Title }}', title, template)
    html_page = re.sub('{{ Content }}', markdown_html, html_page)
    html_page = re.sub('href="/', f'href="{basepath}', html_page)
    html_page = re.sub('src="/', f'src="{basepath}', html_page)

    dest_path.parent.mkdir(parents=True, exist_ok=True)

    with open(dest_path, 'w') as file:
        file.write(html_page)


def generate_page_recursive(entry_path: str, basepath: str):
    replacement = 'public' if basepath == '/' else 'docs'
    files_to_generate = []

    for root, dirs, files in os.walk(entry_path):
        for file in files:
            if '.md' in file:
                files_to_generate.append(os.path.join(root, file))

    for file in files_to_generate:
        dest_file = file.replace('content', replacement)
        dest_file = dest_file.replace('.md', '.html')

        generate_page(file, TEMPLATE_FILE, dest_file, basepath)
