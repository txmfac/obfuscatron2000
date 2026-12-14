import sys
import argparse
from src import obfuscatron1000

def main(args):
    with open(args.filename, "r") as f:
        obfuscatron1000.process_file(f, args.output)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
                    prog='0bfuscatr0n2000',
                    description='Obfuscate Python source code passed as command-line arguments.',
                    epilog='Only files with a .py extension will be processed.')
    parser.add_argument('filename')           
    parser.add_argument('-o', '--output')
    args = parser.parse_args()
    main(args)