# obfuscatron2000

An experimental Python source obfuscation tool based on the abstract syntax tree
(`ast`). It renames function definitions, function parameters, and assigned
local variables, then regenerates the source with `ast.unparse`.

## How It Works

1. The program reads one Python source file passed as a positional argument.
2. The source code is parsed with `ast.parse`.
3. Function names and calls to those functions are renamed.
4. Function parameters and assigned local names are renamed.
5. Module, class, and function docstrings are removed.
6. The result is regenerated with `ast.unparse` and written below `output/`.

Identifiers are generated randomly using the `secrets` module.

## Requirements

- Python 3.9 or newer, recommended for `ast.unparse`
- No external dependencies

## Usage

Run the tool from the project root and provide an output filename:

```bash
python3 main.py src/test.py -o output.py
```

The output filename is resolved inside the project's `output/` directory:

```text
output/output.py
```

For example, `-o result.py` creates `output/result.py`. The `-o/--output`
argument is currently required; running the script without it raises an error.

```bash
python3 main.py src/test.py --output result.py
```

The positional argument can name any readable file, although it is intended to
be Python source. Pass only one input filename at a time.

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
def u4do6(oD6dLRIlly, g6Lfb, gc38):
    lKny = oD6dLRIlly + g6Lfb + gc38
    HLih1HzjU = lKny / 3
    return HLih1HzjU
```

Random names change on every run.

## Current Limitations

- The output option is required and only one input file is supported.
- An existing output file is overwritten.
- Global variables are not renamed; the declared global name also remains part
  of the AST.
- Obfuscation does not consistently handle attributes, dictionary keys,
  imports, nested scopes, or name collisions.
- Renaming parameters and locals can break code that relies on `globals()`,
  `locals()`, introspection, or dynamic names.
- No syntax or behavior validation is performed after transformation.
