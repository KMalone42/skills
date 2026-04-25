#!/bin/bash
#
# Deploy and verify python-validation skill
#

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

set -e

echo "=== Python Validation Skill Deployment ==="
echo ""

# 1. Check file structure
echo "1. Checking file structure..."
for file in SKILL.md run.py src/main.py .acp.yaml; do
    if [ -f "$SCRIPT_DIR/$file" ]; then
        echo "   ✅ $file exists"
    else
        echo "   ❌ $file missing"
        exit 1
    fi
done

# 2. Verify Python dependencies
echo ""
echo "2. Checking Python dependencies..."
if python3 -c "import ast, sys, re, json, traceback, io" 2>/dev/null; then
    echo "   ✅ All standard library imports work"
else
    echo "   ❌ Missing standard library imports"
    exit 1
fi

# 3. Test the validator
echo ""
echo "3. Testing the validator..."
result=$(python3 "$SCRIPT_DIR/run.py" 'print('hello')' 2>&1)
if echo "$result" | grep -q '"status": "accepted"'; then
    echo "   ✅ Validator works correctly"
else
    echo "   ❌ Validator test failed"
    echo "$result"
    exit 1
fi

# 4. Check OpenClaw config
echo ""
echo "4. Checking OpenClaw registration..."
if [ -f "$HOME/.npm-global/lib/node_modules/openclaw/config/sessions/spawn.json" ]; then
    echo "   ✅ OpenClaw config exists"
    echo "   Content:"
    cat "$HOME/.npm-global/lib/node_modules/openclaw/config/sessions/spawn.json" | sed 's/^/     /'
else
    echo "   ⚠️  OpenClaw config not found (optional)"
fi

# 5. Summary
echo ""
echo "=== Deployment Complete ==="
echo ""
echo "Skill location: $SCRIPT_DIR"
echo "Entry point: run.py"
echo "Documentation: SKILL.md"
echo ""
echo "Usage:"
echo "  python3 $SCRIPT_DIR/run.py \"print('hello')\""
echo "  cat code.py | python3 $SCRIPT_DIR/run.py"
echo ""
echo "OpenClaw agent: python-validation"
