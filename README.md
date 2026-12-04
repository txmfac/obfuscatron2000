# obfuscatron2000

An experimental Python obfuscation tool based on the abstract syntax tree (`ast`).
It renames functions and local variables assigned inside functions with random identifiers.

## How It Works

1. The program reads each `.py` file passed as a command-line argument.
2. The source code is parsed with `ast.parse`.
3. Function names are replaced with random identifiers.
4. Local variables assigned in functions are replaced with random identifiers.
5. Function calls are updated when they reference a renamed function.
6. The result is regenerated with `ast.unparse` and written to `output/output.py`.

Identifiers are generated randomly using the `secrets` module.

## Requirements

- Python 3.9 or newer, recommended for `ast.unparse`
- No external dependencies

## Usage

Run the tool from the project root:

```bash
python3 main.py src/test.py
```

The generated file is always written to:

```text
output/output.py
```

You can pass multiple files in one command:

```bash
python3 main.py src/first.py src/second.py
```

Only arguments ending in `.py` are processed.

## Example

Using `src/test.py`:

```python
def calculer_moyenne(a, b, c):
    total = a + b + c
    resultat = total / 3
    return resultat
```

An execution can produce an equivalent variant like this:

```python
def HCuPhmJyeGbOOzxk(a, b, c):
    IhGDsuod6G = a + b + c
    r8fXibIkzE = IhGDsuod6G / 3
    return r8fXibIkzE
```

Random names change on every run.

## Project Structure

- `main.py`: command-line entry point at the project root
- `src/__init__.py`: marks `src` as a Python package
- `src/obfuscatron1000.py`: AST parsing and transformation
- `src/tools.py`: random identifier generation and output writing
- `src/test.py`: example Python input
- `output/output.py`: generated obfuscated output

## Current Limitations

- The output is always named `output/output.py` and overwrites an existing file.
- Processing multiple input files produces one shared output file, which is overwritten by each file.
- Obfuscation only handles function definitions, function calls, and assigned local variables.
- Name collisions, attributes, dictionary keys, imports, and similar constructs are not fully handled.
- No syntax or behavior validation is performed after transformation.
- This project is primarily experimental and is not a complete or secure Python obfuscation solution.
