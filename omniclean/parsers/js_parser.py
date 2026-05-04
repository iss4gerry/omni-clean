import re
from ..common import Definition

class JSParser:
    """Handles pattern-based analysis for JavaScript and TypeScript files."""
    
    # Pre-compiled Regex Patterns for performance
    FUNC_PATTERN = re.compile(r'(?:function\s+([a-zA-Z0-9_$]+)|const\s+([a-zA-Z0-9_$]+)\s*=\s*(?:\([^)]*\)|[a-zA-Z0-9_$]+)\s*=>)')
    CLASS_PATTERN = re.compile(r'class\s+([a-zA-Z0-9_$]+)')
    VAR_PATTERN = re.compile(r'(?:var|let|const)\s+([a-zA-Z0-9_$]+)\s*=')
    USAGE_PATTERN = re.compile(r'\b([a-zA-Z0-9_$]+)\b')
    
    KEYWORDS = {
        'function', 'const', 'let', 'var', 'class', 'return', 'if', 'else', 
        'for', 'while', 'import', 'export', 'from', 'default', 'true', 
        'false', 'null', 'undefined', 'async', 'await', 'try', 'catch'
    }

    @staticmethod
    def parse(file_path):
        definitions = []
        usages = set()
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            for i, line in enumerate(lines, 1):
                clean_line = line
                
                # Check for Function definitions
                f_match = JSParser.FUNC_PATTERN.search(line)
                if f_match:
                    name = f_match.group(1) or f_match.group(2)
                    if name:
                        definitions.append(Definition(name, 'Function', i, str(file_path)))
                        clean_line = clean_line.replace(f_match.group(0), "")
                
                # Check for Class definitions
                c_match = JSParser.CLASS_PATTERN.search(line)
                if c_match:
                    name = c_match.group(1)
                    definitions.append(Definition(name, 'Class', i, str(file_path)))
                    clean_line = clean_line.replace(c_match.group(0), "")
                
                # Check for Variable declarations
                v_match = JSParser.VAR_PATTERN.search(line)
                if v_match:
                    name = v_match.group(1)
                    if name and not any(d.name == name for d in definitions):
                        definitions.append(Definition(name, 'Variable', i, str(file_path)))
                        clean_line = clean_line.replace(v_match.group(0), "")

                # Detect Usages in the remaining line content
                words = JSParser.USAGE_PATTERN.findall(clean_line)
                for w in words:
                    if w not in JSParser.KEYWORDS:
                        usages.add(w)
                            
        except Exception:
            pass
            
        return definitions, usages
