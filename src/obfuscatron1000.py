import ast
from . import tools

def rename_functions(parsed_file):
    func_names = {}
    for node in ast.walk(parsed_file):
        if (isinstance(node, ast.FunctionDef)):
            print("Function name" + node.name)
            func_names[node.name] = tools.generate_random_var(16)
    return func_names

def process_file(file):
    parsed_file = ast.parse(file.read())
    func_names = rename_functions(parsed_file)
    print(func_names)
    print(f"Parsed file type: {type(parsed_file).__name__}")

    for node in ast.walk(parsed_file):
        if isinstance(node, ast.FunctionDef):
            if node.name in func_names:
                node.name = func_names[node.name]
            print(f"Function name: {node.name}")
            get_var_function(node)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in func_names:
            node.func.id = func_names[node.func.id]
            
    
    obfuscated_file = ast.unparse(parsed_file)
    tools.save_files(obfuscated_file)
    
def change_var(function, var_names):
    for sub_node in ast.walk(function):
        if isinstance(sub_node, ast.Name):
            if sub_node.id in var_names:
                sub_node.id = var_names[sub_node.id]
        elif isinstance(sub_node, ast.arg):
            if sub_node.arg in var_names:
                sub_node.arg = var_names[sub_node.arg]
    return sub_node

def get_var_function(function):
    var_names = {}

    for arg_node in function.args.args:
        var_names[arg_node.arg] = tools.generate_random_var(6)
    for sub_node in ast.walk(function):
        if isinstance(sub_node, ast.Assign):
            for target in sub_node.targets:
                if isinstance(target, ast.Name):
                    print(target.id)
                    var_names[target.id] = tools.generate_random_var(10)
    change_var(function, var_names)
    print(var_names)
    return var_names