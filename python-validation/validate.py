#!/bin/bash
#
# python-validation - Validate Python code
# Usage: ./validate.py <code>
#

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VALIDATOR="$SCRIPT_DIR/run.py"

# Check if argument provided
if [ -z "$1" ]; then
    echo "Usage: $0 'print(\'hello\')'"
    echo "Or: $0 <file>
    exit 1
fi

# Handle heredoc
if [[ "$1" == ">>EOF" ]]; then
    read -r -d '' code
else
    # Handle simple single/double quotes
    if [[ "$1" == \"*\"\"\"* ]]; then
        # Double quotes - check for single quotes inside
        code=$(echo "$1" | sed 's/^"//;s/"$//')
    elif [[ "$1" == \"*\"* ]]; then
        # Single quotes - escape internal single quotes
        code=$(echo "$1" | sed 's/^\x27//;s/\x27$//')
    else
        # Assume it's a file path
        code=$(cat "$1")
    fi
fi

# Run validator
python3 "$VALIDATOR" "$code"
