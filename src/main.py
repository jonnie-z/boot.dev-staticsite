import shutil
import os

from generator import generate_page_recursive


def main():
    if os.path.isdir('./public'):
        shutil.rmtree('./public')

    shutil.copytree('./static', './public')

    generate_page_recursive('./content')


main()
