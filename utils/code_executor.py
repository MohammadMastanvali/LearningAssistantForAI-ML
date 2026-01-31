import ast

def detect_dependencies(code):
    libs = set()
    tree = ast.parse(code)

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for n in node.names:
                libs.add(n.name)
        elif isinstance(node, ast.ImportFrom):
            libs.add(node.module)

    return list(libs)
