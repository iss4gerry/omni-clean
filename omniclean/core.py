import os
from pathlib import Path
from .common import Colors
from .parsers.python_parser import PythonParser
from .parsers.js_parser import JSParser

class OmniCleanCore:
    """Core engine to manage scanning and reporting."""
    
    IGNORE_DIRS = {'.git', '__pycache__', 'venv', 'node_modules', 'dist', '.next', 'out'}
    JS_EXTENSIONS = {'.js', '.jsx', '.ts', '.tsx'}

    def __init__(self, target_dir, language='auto'):
        self.target_dir = os.path.abspath(target_dir)
        self.language = language
        self.definitions = []
        self.usages = set()

    def run(self):
        files = self._collect_files()
        print(f"{Colors.BLUE}⚡ Scanning {len(files)} files in '{os.path.basename(self.target_dir)}'...{Colors.RESET}\n")

        for file_path in files:
            defs, usgs = self._parse_file(file_path)
            self.definitions.extend(defs)
            self.usages.update(usgs)

        unused = self._find_unused()
        self._report(unused)

    def _collect_files(self):
        collected = []
        for root, dirs, files in os.walk(self.target_dir):
            # Prune ignored directories
            dirs[:] = [d for d in dirs if d not in self.IGNORE_DIRS]
            
            for file in files:
                path = Path(root) / file
                if self._should_scan(path):
                    collected.append(path)
        return collected

    def _should_scan(self, path):
        ext = path.suffix
        if self.language == 'py' and ext == '.py': return True
        if self.language == 'js' and ext in self.JS_EXTENSIONS: return True
        if self.language == 'auto':
            return ext == '.py' or ext in self.JS_EXTENSIONS
        return False

    def _parse_file(self, path):
        if path.suffix == '.py':
            return PythonParser.parse(path)
        return JSParser.parse(path)

    def _find_unused(self):
        return [d for d in self.definitions if d.name not in self.usages]

    def _report(self, unused):
        if not unused:
            print(f"{Colors.GREEN}✨ Codebase is clean! No unused definitions found.{Colors.RESET}")
            return

        print(f"{Colors.BOLD}{'FILE':<30} | {'TYPE':<10} | {'NAME':<25} | {'LINE'}{Colors.RESET}")
        print("-" * 80)
        
        for item in sorted(unused, key=lambda x: (x.file, x.line)):
            rel_path = os.path.relpath(item.file, self.target_dir)
            type_color = Colors.YELLOW if item.type == 'Class' else Colors.BLUE
            
            print(f"{rel_path[:30]:<30} | {type_color}{item.type:<10}{Colors.RESET} | "
                  f"{Colors.BOLD}{item.name:<25}{Colors.RESET} | {item.line}")

        print(f"\n{Colors.RED}✖ Found {len(unused)} unused definitions.{Colors.RESET}")
