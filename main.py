import sys
from src import obfuscatron1000

def main():
    for arg in sys.argv[1:]:
        if arg.endswith(".py"):
           with open(arg, "r") as f:
               obfuscatron1000.process_file(f)

if __name__ == "__main__":
    main()