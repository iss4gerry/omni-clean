# OmniClean CLI 🧼
**Professional-grade static analysis tool to hunt down unused code.**

OmniClean is a lightweight command-line utility designed to keep your codebase lean and maintainable. It scans your project directories to identify functions, classes, and global variables that are defined but never referenced anywhere else in the project.

Currently supports **Python**, **JavaScript**, and **TypeScript**.

## Key Features
- **Multi-Language Support**: Seamlessly scans `.py`, `.js`, `.jsx`, `.ts`, and `.tsx` files.
- **AST-Based Analysis**: Uses Python's native Abstract Syntax Tree (AST) for highly accurate Python scanning.
- **Pattern-Based JS Analysis**: Smart regex-based detection for JavaScript/TypeScript environments.
- **Zero Configuration**: Works out of the box with sensible defaults for ignoring `node_modules`, `venv`, and build folders.
- **Modular Architecture**: Clean, decoupled code structure making it easy to extend with new language parsers.

## Project Structure
```text
omniclean/
├── core.py           # The engine: manages file collection and orchestration
├── common.py         # Shared types and terminal UI utilities
└── parsers/          
    ├── python_parser.py  # AST-based static analysis for Python
    └── js_parser.py      # Regex-based analysis for JS/TS
run_omniclean.py      # CLI Entry point
```

## Getting Started

### Prerequisites
- Python 3.8 or higher.
- No external dependencies required.

### Installation
Clone this repository to your local machine:
```bash
git clone https://github.com/yourusername/omniclean.git
cd omniclean
```

## Usage

Run the scanner on your current directory:
```bash
python3 run_omniclean.py .
```

### Advanced Options
Specify a target language to speed up the scan:
```bash
# Scan only JavaScript/TypeScript files
python3 run_omniclean.py ./src --lang js

# Scan only Python files
python3 run_omniclean.py ./backend --lang py
```

Check the version:
```bash
python3 run_omniclean.py --version
```

## How It Works
OmniClean operates in three phases:
1. **Discovery**: It traverses your directory tree, filtering out ignored paths like `.git` or `node_modules`.
2. **Parsing**: 
    - For **Python**, it builds an AST to distinguish between declarations and actual usage (load operations).
    - For **JS/TS**, it identifies export/function patterns and matches them against identifiers in the rest of the code.
3. **Diffing**: It compares the set of all "Definitions" against the set of all "Usages". Anything defined but not used is reported as a "zombie."

## Roadmap
- [ ] Support for CSS/SCSS unused variable detection.
- [ ] JSON export for CI/CD integration.
- [ ] Auto-fix feature to comment out unused code blocks.

## License
MIT License. Feel free to use and contribute.

---

*Handcrafted for developers who care about clean code.*
