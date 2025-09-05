import os
import shutil
import sys

from generator import generate_page_recursive


def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = '/'
    
    buildpath = './public' if basepath == '/' else './docs'

    if os.path.isdir(buildpath):
        shutil.rmtree(buildpath)

    shutil.copytree('./static', buildpath)

    generate_page_recursive('./content', basepath)


main()
