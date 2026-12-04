# obfuscatron2000

An experimental Python obfuscation tool based on the abstract syntax tree (`ast`).
It renames local variables assigned inside functions with random identifiers.

## How It Works

1. The program reads a Python file passed as an argument.
2. The source code is parsed with `ast.parse`.
3. Variable names assigned in each function are replaced in the syntax tree.
4. The result is regenerated with `ast.unparse` and written to `output.py`.

Identifiers are generated randomly using the `secrets` module.

## Requirements

- Python 3.9 or newer, recommended for `ast.unparse`
- No external dependencies

## Usage

Run the tool from the `src` directory:

```bash
python3 main.py test.py
```

The generated file is created in the directory from which the command is run:

```text
output.py
```

You can pass multiple files in one command:

```bash
python3 main.py first.py second.py
```

Only arguments ending in `.py` are processed.

## Example

Using `test.py`:

```python
def calculer_moyenne(a, b, c):
    total = a + b + c
    resultat = total / 3
    return resultat
```

An execution can produce an equivalent variant like this:

```python
def calculer_moyenne(a, b, c):
    MhP4ZMZNhh = a + b + c
    bSGAEcao4e = MhP4ZMZNhh / 3
    return bSGAEcao4e
```

Random names change on every run.

## Project Structure

- `src/main.py`: command-line entry point
- `src/obfuscatron1000.py`: AST parsing and transformation
- `src/tools.py`: random identifier generation
- `src/test.py`: example Python input
- `src/output.py`: example generated output
