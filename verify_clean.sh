#!/bin/bash
echo "🔍 Verifying project is clean for GitHub..."
echo

errors=0

# Check for API keys
echo "1. Checking for API keys..."
if grep -r "sk-ant-" . --exclude-dir=venv --exclude-dir=.git --exclude="*.md" 2>/dev/null | grep -v ".env.example" | grep -v "your_api_key_here" | grep -v "sk-ant-your" | grep -v "sk-ant-..."; then
    echo "❌ Found potential API keys!"
    errors=$((errors+1))
else
    echo "✅ No API keys found"
fi
echo

# Check for personal info
echo "2. Checking for personal information..."
if grep -r "dmukunthu" . --exclude-dir=venv --exclude-dir=.git 2>/dev/null; then
    echo "❌ Found personal information!"
    errors=$((errors+1))
else
    echo "✅ No personal info found"
fi
echo

# Check for internal URLs
echo "3. Checking for internal/Salesforce URLs..."
if grep -r "\.sfdc\.\|sfproxy" . --exclude-dir=venv --exclude-dir=.git 2>/dev/null; then
    echo "❌ Found internal URLs!"
    errors=$((errors+1))
else
    echo "✅ No internal URLs found"
fi
echo

# Check for absolute paths
echo "4. Checking for absolute paths in docs..."
if grep -r "/Users/" . --exclude-dir=venv --exclude-dir=.git --include="*.md" 2>/dev/null | grep -v "/path/to/"; then
    echo "❌ Found absolute paths!"
    errors=$((errors+1))
else
    echo "✅ No absolute paths found"
fi
echo

# Check for large files
echo "5. Checking for large files..."
large_files=$(find . -type f -size +5M ! -path "*/venv/*" ! -path "*/.git/*" 2>/dev/null)
if [ -n "$large_files" ]; then
    echo "⚠️  Large files found:"
    echo "$large_files"
else
    echo "✅ No large files found"
fi
echo

# Check .gitignore exists
echo "6. Checking .gitignore..."
if [ -f ".gitignore" ]; then
    echo "✅ .gitignore exists"
else
    echo "❌ .gitignore missing!"
    errors=$((errors+1))
fi
echo

# Check .env.example exists
echo "7. Checking .env.example..."
if [ -f ".env.example" ]; then
    echo "✅ .env.example exists"
else
    echo "❌ .env.example missing!"
    errors=$((errors+1))
fi
echo

# Check LICENSE
echo "8. Checking LICENSE..."
if [ -f "LICENSE" ]; then
    echo "✅ LICENSE exists"
else
    echo "❌ LICENSE missing!"
    errors=$((errors+1))
fi
echo

# Summary
echo "═══════════════════════════════════════"
if [ $errors -eq 0 ]; then
    echo "✅ All checks passed! Ready for GitHub"
else
    echo "❌ Found $errors issue(s). Please fix before publishing."
fi
echo "═══════════════════════════════════════"
