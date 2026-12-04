import ast 
import tools

def process_file(file):
    parsed_file = ast.parse(file.read())
    print(f"Parsed file type: {type(parsed_file).__name__}")

    for node in ast.walk(parsed_file):
        if isinstance(node, ast.FunctionDef):
            print(f"Function name: {node.name}")
            get_var_function(node)
            
    
    obfuscated_file = ast.unparse(parsed_file)
    with open("output.py", "w") as o:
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
                    var_names[target.id] = tools.generate_random_var(10)
    change_var(function, var_names)
    print(var_names)
    return var_names