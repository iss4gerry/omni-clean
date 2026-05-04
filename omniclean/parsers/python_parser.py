import ast
from ..common import Definition

class PythonParser:
    """Handles static analysis for Python files using the AST module."""
    
    @staticmethod
    def parse(file_path):
        definitions = []
        usages = set()
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                tree = ast.parse(content)
            
            # Inject parent references for scope detection
            for node in ast.walk(tree):
                for child in ast.iter_child_nodes(node):
                    child.parent = node
            tree.parent = None

            for node in ast.walk(tree):
                # Detect Functions
                if isinstance(node, ast.FunctionDef):
                    if not node.name.startswith('_') and not node.name.startswith('visit_') and node.name != 'main':
                        definitions.append(Definition(node.name, 'Function', node.lineno, str(file_path)))
                
                # Detect Classes
                elif isinstance(node, ast.ClassDef):
                    if not node.name.startswith('_'):
                        definitions.append(Definition(node.name, 'Class', node.lineno, str(file_path)))
                
                # Detect Global Variables (Module level)
                elif isinstance(node, ast.Assign):
                    if hasattr(node, 'parent') and isinstance(node.parent, ast.Module):
                        for target in node.targets:
                            if isinstance(target, ast.Name) and not target.id.startswith('_'):
                                definitions.append(Definition(target.id, 'Variable', target.lineno, str(file_path)))
                
                # Detect Usage (Load operations)
                elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
                    usages.add(node.id)
                elif isinstance(node, ast.Attribute):
                    usages.add(node.attr)
                    
        except Exception as e:
            # Silently catch or handle error logging if needed
            pass
            
        return definitions, usages
