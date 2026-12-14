import secrets
import string
from pathlib import Path
from random import randint

def generate_random_var():
    alphabet = string.digits + string.ascii_letters + "_"
    random_var = "".join(secrets.choice(string.ascii_letters))
    random_var += "".join(secrets.choice(alphabet) for _ in range((randint(3,10)) - 1))
    return random_var

def save_files(obfuscated_file, output_file):
    project_root = Path(__file__).resolve().parent.parent
    output_directory = project_root / "output"
    output_directory.mkdir(parents=True, exist_ok=True)
    with open(output_directory / output_file, "w") as output_file:
        output_file.write(obfuscated_file)
    