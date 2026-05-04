import argparse
import sys
from omniclean.core import OmniCleanCore
from omniclean.common import Colors

def main():
    parser = argparse.ArgumentParser(
        description="OmniClean CLI: A professional-grade unused code detector."
    )
    parser.add_argument(
        "dir", 
        nargs="?", 
        default=".", 
        help="Target directory to scan (default: current)"
    )
    parser.add_argument(
        "--lang", 
        choices=["py", "js", "auto"], 
        default="auto", 
        help="Target language (py, js, or auto)"
    )
    parser.add_argument(
        "--version", 
        action="version", 
        version="OmniClean CLI v1.0.0"
    )

    args = parser.parse_args()

    print(f"{Colors.BOLD}{Colors.GREEN}OmniClean CLI 🧼{Colors.RESET}")
    print(f"{Colors.BLUE}Professional Unused Code Detector{Colors.RESET}\n")

    try:
        app = OmniCleanCore(args.dir, args.lang)
        app.run()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Scan aborted by user.{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}Fatal Error: {e}{Colors.RESET}")
        sys.exit(1)

if __name__ == "__main__":
    main()
