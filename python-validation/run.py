import sys
import json
from src.main import validate_python_code

def main():
    if len(sys.argv) > 1:
        code = sys.argv[1]
    else:
        try:
            code = sys.stdin.read()
        except Exception as e:
            print(json.dumps({"error": f"Failed to read code: {str(e)}"}))
            sys.exit(1)
    
    if not code.strip():
        print(json.dumps({"error": "No code provided"}))
        sys.exit(1)
    
    try:
        result = validate_python_code(code)
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e), "status": "error"}))
        sys.exit(1)

if __name__ == "__main__":
    main()