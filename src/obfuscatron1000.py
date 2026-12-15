import ast
from . import tools

def rename_functions(parsed_file):
    func_names = {}
    for node in ast.walk(parsed_file):
        if (isinstance(node, (ast.FunctionDef, ast.ClassDef))):
            func_names[node.name] = tools.generate_random_var()
    return func_names

def change_global_var(parsed_file, global_names):
    for stmt in parsed_file.body:
        if isinstance(stmt, ast.Assign):
            for target in stmt.targets:
                if isinstance(target, ast.Name):
                    target.id = global_names[target.id]


def get_global_var(parsed_file):
    global_names = {}
    for stmt in parsed_file.body:
        if isinstance(stmt, ast.Assign):
            for target in stmt.targets:
                if isinstance(target, ast.Name):
                    global_names[target.id] = tools.generate_random_var()
    change_global_var(parsed_file, global_names)
    print(global_names)
    return global_names

def process_file(file, output):
    parsed_file = ast.parse(file.read())
    func_names = rename_functions(parsed_file)
    global_names = get_global_var(parsed_file)

    for node in ast.walk(parsed_file):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef)):
            if (node.body and isinstance(node.body[0], ast.Expr) and isinstance(node.body[0].value, ast.Constant) and isinstance(node.body[0].value.value, str)):
                node.body.pop(0)
        if isinstance(node, (ast.FunctionDef)):
            if node.name in func_names:
                node.name = func_names[node.name]
            get_var_function(node, global_names)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in func_names:
            node.func.id = func_names[node.func.id]
        elif isinstance(node, ast.ClassDef):
            if node.name in func_names:
                node.name = func_names[node.name]

    obfuscated_file = ast.unparse(parsed_file)
    tools.save_files(obfuscated_file, output)
    
def change_var(function, var_names, global_names):
    for sub_node in ast.walk(function):
        if isinstance(sub_node, ast.Name):
            if sub_node.id in global_names:
                sub_node.id = global_names[sub_node.id]
            elif sub_node.id in var_names:
                sub_node.id = var_names[sub_node.id]
        elif isinstance(sub_node, ast.arg):
            if sub_node.arg in global_names:
                sub_node.arg = global_names[sub_node.arg]
            elif sub_node.arg in var_names:
                sub_node.arg = var_names[sub_node.arg]
        elif (isinstance(sub_node, ast.Global)):
            for i in range(0,len(sub_node.names)):
                if sub_node.names[i] in global_names:
                    sub_node.names[i] = global_names[sub_node.names[i]]

    return sub_node

def get_var_function(function, global_names):
    var_names = {}

    for arg_node in function.args.args:
        var_names[arg_node.arg] = tools.generate_random_var()
    for sub_node in ast.walk(function):
        if isinstance(sub_node, ast.Assign):
            for target in sub_node.targets:
                if isinstance(target, ast.Name):
                    var_names[target.id] = tools.generate_random_var()

    change_var(function, var_names, global_names)

    return var_names