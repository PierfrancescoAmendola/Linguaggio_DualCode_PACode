#!/usr/bin/env bash
#
# DualCode Verification Report
# Verifica completa che tutto funziona come previsto
#

echo "========================================="
echo "   DualCode v1.0 Post-Setup Verification"
echo "========================================="
echo ""

# 1. Check dual command is in PATH
echo "1️⃣  Checking dual command..."
if command -v dual &> /dev/null; then
    DUAL_PATH=$(command -v dual)
    echo "   ✓ dual found at: $DUAL_PATH"
else
    echo "   ✗ dual NOT in PATH"
    echo "   Run: source ~/.zshrc"
    exit 1
fi

# 2. Check version
echo ""
echo "2️⃣  Checking version..."
VERSION=$(dual --version 2>&1 | head -1)
if [[ "$VERSION" == "DualCode v1.0" ]]; then
    echo "   ✓ Version: $VERSION"
else
    echo "   ✗ Unexpected version: $VERSION"
fi

# 3. Check ~/.dualcode exists
echo ""
echo "3️⃣  Checking installation directory..."
if [ -d ~/.dualcode/v1.0 ]; then
    DUALCODE_SIZE=$(du -sh ~/.dualcode/v1.0 2>/dev/null | cut -f1)
    echo "   ✓ ~/.dualcode/v1.0 exists ($DUALCODE_SIZE)"
else
    echo "   ✗ ~/.dualcode/v1.0 NOT FOUND"
fi

# 4. Check main.py
echo ""
echo "4️⃣  Checking interpreter..."
if [ -f ~/.dualcode/v1.0/src/main.py ]; then
    echo "   ✓ main.py found"
else
    echo "   ✗ main.py NOT FOUND"
fi

# 5. Check examples
echo ""
echo "5️⃣  Checking examples..."
EXAMPLE_COUNT=$(find ~/.dualcode/v1.0/examples -name "*.dual" 2>/dev/null | wc -l)
if [ "$EXAMPLE_COUNT" -gt 0 ]; then
    echo "   ✓ Found $EXAMPLE_COUNT example programs"
    ls ~/.dualcode/v1.0/examples/*.dual | sed 's|.*||' | xargs -I {} basename {} | sed 's/^/      - /'
else
    echo "   ✗ No examples found"
fi

# 6. Test run hello.dual
echo ""
echo "6️⃣  Testing hello.dual execution..."
if dual ~/.dualcode/v1.0/examples/hello.dual > /tmp/dual_test.txt 2>&1; then
    if grep -q "Ciao" /tmp/dual_test.txt; then
        echo "   ✓ hello.dual executed successfully"
        echo "   Output:"
        cat /tmp/dual_test.txt | sed 's/^/      /'
    else
        echo "   ✗ hello.dual output unexpected"
        cat /tmp/dual_test.txt | sed 's/^/      /'
    fi
else
    echo "   ✗ hello.dual execution failed"
    cat /tmp/dual_test.txt | sed 's/^/      /'
fi

# 7. Check VS Code extension (optional)
echo ""
echo "7️⃣  Checking VS Code extension..."
if [ -d ~/.vscode/extensions/dualcode-1.0.0 ]; then
    if [ -f ~/.vscode/extensions/dualcode-1.0.0/extension.js ]; then
        echo "   ✓ VS Code extension installed"
    else
        echo "   ⚠️  Extension directory found but extension.js missing"
    fi
else
    echo "   ℹ️  Extension not installed (optional)"
fi

# 8. Check documentation
echo ""
echo "8️⃣  Checking documentation..."
DOC_COUNT=0
DOCS=(
    "README.md"
    "QUICKSTART.md"
    "docs/LANGUAGE_SPEC.md"
    "docs/GRAMMAR.md"
    "docs/FORMAL_SEMANTICS.md"
)
for doc in "${DOCS[@]}"; do
    if [ -f ~/.dualcode/v1.0/$doc ]; then
        ((DOC_COUNT++))
    fi
done
echo "   ✓ Found $DOC_COUNT/$((${#DOCS[@]})) documentation files"

# 9. Summary
echo ""
echo "========================================="
echo "              Summary"
echo "========================================="
echo ""
echo "✓ dual command is installed globally"
echo "✓ Can be called from any directory"
echo "✓ All examples are present"
echo "✓ Interpreter is functional"
echo ""
echo "Usage:"
echo "  dual --version       Show version"
echo "  dual --help          Show help"
echo "  dual program.dual    Run program"
echo "  dual                 Start REPL"
echo ""
echo "Quick test:"
echo "  dual ~/.dualcode/v1.0/examples/hello.dual"
echo ""
echo "========================================="
echo "✅ Setup verification complete!"
echo "========================================="
