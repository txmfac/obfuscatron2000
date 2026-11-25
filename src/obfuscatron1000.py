import ast 
import secrets
import string

def generate_random_var(length):
    alphabet = string.digits + string.ascii_letters
    return "".join(secrets.choice(alphabet) for _ in range(length))

def obsucatron1000(file):
    parsed_file = ast.parse(file.read())
    print(f"Parsed file type: {type(parsed_file).__name__}")

    for node in ast.walk(parsed_file):
        if isinstance(node, ast.FunctionDef):
            print(f"Function name: {node.name}")
            get_var_function(node)
            
    
    obfuscated_file = ast.unparse(parsed_file)
    with open("output.py", "wx") as o:
        o.write(obfuscated_file)
        

def change_var(function, var_names):
    for sub_node in ast.walk(function):
        if isinstance(sub_node, ast.Name):
            if sub_node.id in var_names:
                sub_node.id = var_names[sub_node.id]
    return sub_node

def get_var_function(function):
    var_names = {}

    for sub_node in ast.walk(function):
        if isinstance(sub_node, ast.Assign):
            for target in sub_node.targets:
                if isinstance(target, ast.Name):
                    print(target.id)
                    var_names[target.id] = generate_random_var(7)
    change_var(function, var_names)
    print(var_names)
    return var_names


with open("test.py", "r") as f:
    obsucatron1000(f)