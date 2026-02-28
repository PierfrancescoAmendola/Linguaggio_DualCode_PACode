#!/bin/bash
#
# DualCode Installation & Configuration Test Script
# Verifica che tutto sia configurato correttamente
#

# Colori per output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  DualCode v1.0 Installation Checker${NC}"
echo -e "${BLUE}========================================${NC}\n"

# Counter per test passati e falliti
PASSED=0
FAILED=0

# Test 1: Python availability
echo -n "Checking Python 3... "
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
    echo -e "${GREEN}✓${NC} Found: Python $PYTHON_VERSION"
    ((PASSED++))
else
    echo -e "${RED}✗${NC} Python 3 not found"
    ((FAILED++))
fi

# Test 2: CLI wrapper script exists
echo -n "Checking CLI wrapper... "
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ -f "$SCRIPT_DIR/dual" ]; then
    echo -e "${GREEN}✓${NC} Found at $SCRIPT_DIR/dual"
    ((PASSED++))
else
    echo -e "${RED}✗${NC} CLI wrapper not found"
    ((FAILED++))
fi

# Test 3: CLI wrapper is executable
echo -n "Checking CLI wrapper permissions... "
if [ -x "$SCRIPT_DIR/dual" ]; then
    echo -e "${GREEN}✓${NC} Executable"
    ((PASSED++))
else
    echo -e "${YELLOW}⚠${NC} Not executable. Run: chmod +x $SCRIPT_DIR/dual"
    ((FAILED++))
fi

# Test 4: main.py exists
echo -n "Checking main.py... "
if [ -f "$SCRIPT_DIR/src/main.py" ]; then
    echo -e "${GREEN}✓${NC} Found at $SCRIPT_DIR/src/main.py"
    ((PASSED++))
else
    echo -e "${RED}✗${NC} main.py not found"
    ((FAILED++))
fi

# Test 5: Syntax highlighting files
echo -n "Checking VS Code syntax highlighting... "
if [ -f "$SCRIPT_DIR/syntaxes/dualcode.tmLanguage.json" ]; then
    echo -e "${GREEN}✓${NC} Grammar file found"
    ((PASSED++))
else
    echo -e "${RED}✗${NC} Grammar file not found"
    ((FAILED++))
fi

# Test 6: Language configuration
echo -n "Checking language configuration... "
if [ -f "$SCRIPT_DIR/language-configuration.json" ]; then
    echo -e "${GREEN}✓${NC} Config found"
    ((PASSED++))
else
    echo -e "${RED}✗${NC} Language config not found"
    ((FAILED++))
fi

# Test 7: Code snippets
echo -n "Checking code snippets... "
if [ -f "$SCRIPT_DIR/snippets/dualcode.json" ]; then
    echo -e "${GREEN}✓${NC} Snippets found"
    ((PASSED++))
else
    echo -e "${RED}✗${NC} Snippets not found"
    ((FAILED++))
fi

# Test 8: Extension.js
echo -n "Checking VS Code extension... "
if [ -f "$SCRIPT_DIR/extension.js" ]; then
    echo -e "${GREEN}✓${NC} Extension.js found"
    ((PASSED++))
else
    echo -e "${RED}✗${NC} Extension.js not found"
    ((FAILED++))
fi

# Test 9: Package.json for extension
echo -n "Checking extension metadata... "
if [ -f "$SCRIPT_DIR/package.json" ]; then
    echo -e "${GREEN}✓${NC} package.json found"
    ((PASSED++))
else
    echo -e "${RED}✗${NC} package.json not found"
    ((FAILED++))
fi

# Test 10: Example programs
echo -n "Checking example programs... "
EXAMPLE_COUNT=$(find "$SCRIPT_DIR/examples" -name "*.dual" 2>/dev/null | wc -l)
if [ "$EXAMPLE_COUNT" -gt 0 ]; then
    echo -e "${GREEN}✓${NC} Found $EXAMPLE_COUNT examples"
    ((PASSED++))
else
    echo -e "${RED}✗${NC} No example files found"
    ((FAILED++))
fi

# Test 11: Documentation
echo -n "Checking documentation... "
DOC_COUNT=0
[ -f "$SCRIPT_DIR/README.md" ] && ((DOC_COUNT++))
[ -f "$SCRIPT_DIR/QUICKSTART.md" ] && ((DOC_COUNT++))
[ -f "$SCRIPT_DIR/docs/LANGUAGE_SPEC.md" ] && ((DOC_COUNT++))
[ -f "$SCRIPT_DIR/docs/GRAMMAR.md" ] && ((DOC_COUNT++))
[ -f "$SCRIPT_DIR/docs/FORMAL_SEMANTICS.md" ] && ((DOC_COUNT++))

if [ "$DOC_COUNT" -ge 4 ]; then
    echo -e "${GREEN}✓${NC} Found $DOC_COUNT documentation files"
    ((PASSED++))
else
    echo -e "${YELLOW}⚠${NC} Only $DOC_COUNT documentation files found"
    ((FAILED++))
fi

# Test 12: CLI wrapper --help works
echo -n "Testing CLI wrapper --help... "
if "$SCRIPT_DIR/dual" --help &> /dev/null; then
    echo -e "${GREEN}✓${NC} Help command works"
    ((PASSED++))
else
    echo -e "${YELLOW}⚠${NC} Help command returned error"
    ((FAILED++))
fi

# Test 13: CLI wrapper --version works
echo -n "Testing CLI wrapper --version... "
VERSION=$("$SCRIPT_DIR/dual" --version 2>&1 | head -1)
if [[ "$VERSION" == "DualCode v1.0" ]]; then
    echo -e "${GREEN}✓${NC} Version check works"
    ((PASSED++))
else
    echo -e "${YELLOW}⚠${NC} Version check returned: $VERSION"
    ((FAILED++))
fi

# Test 14: Try running a simple example
echo -n "Testing interpreter with hello.dual... "
if [ -f "$SCRIPT_DIR/examples/hello.dual" ]; then
    OUTPUT=$("$SCRIPT_DIR/dual" "$SCRIPT_DIR/examples/hello.dual" 2>&1 | head -1)
    if [ -n "$OUTPUT" ]; then
        echo -e "${GREEN}✓${NC} Executed successfully"
        ((PASSED++))
    else
        echo -e "${YELLOW}⚠${NC} Execution produced no output"
        ((FAILED++))
    fi
fi

# Summary
echo ""
echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}Test Results${NC}"
echo -e "${BLUE}========================================${NC}"
echo -e "${GREEN}Passed: $PASSED${NC}"
echo -e "${RED}Failed: $FAILED${NC}"
TOTAL=$((PASSED + FAILED))
PERCENTAGE=$((PASSED * 100 / TOTAL))
echo "Total: $PASSED/$TOTAL ($PERCENTAGE%)"
echo ""

if [ $FAILED -eq 0 ]; then
    echo -e "${GREEN}✓ All tests passed! DualCode is ready to use.${NC}"
    echo ""
    echo "Next steps:"
    echo "  1. Install CLI wrapper: sudo cp dual /usr/local/bin/"
    echo "  2. Install VS Code extension: see INSTALLATION.md"
    echo "  3. Try: dual examples/hello.dual"
    exit 0
else
    echo -e "${RED}✗ Some tests failed. See above for details.${NC}"
    echo ""
    echo "Troubleshooting:"
    echo "  - Run: chmod +x dual"
    echo "  - Check Python: python3 --version"
    echo "  - See INSTALLATION.md for more help"
    exit 1
fi
