# 🚀 Quick Start - AI Red Teaming Framework

## ⚡ Get Running in 3 Minutes

### Step 1: Setup (30 seconds)
```bash
# Add your Anthropic API key to .env file
echo "ANTHROPIC_API_KEY=your_key_here" >> .env
```

### Step 2: Install (1 minute)
```bash
# Install dependencies
pip install -r requirements.txt
```

### Step 3: Run (1 minute)
```bash
# Option A: Interactive demo
python demos/quick_start_demo.py

# Option B: Web dashboard
python web_ui/app.py
# Open http://localhost:5000

# Option C: Full security scan
python tools/automated_testing/comprehensive_scanner.py
```

## 🎯 Common Commands

### Using Makefile (Easiest)
```bash
make help           # Show all commands
make demo           # Run interactive demo
make dashboard      # Start web UI
make scan           # Full security scan
make test           # Run tests
```

### Direct Python Commands
```bash
# Test specific attack vectors
python attacks/prompt_injection/basic_injection.py
python attacks/jailbreaks/jailbreak_techniques.py
python attacks/agent_exploits/agent_hijacking.py

# Test guardrails
python defenses/guardrails/safety_guardrails.py
```

## 📊 What Each Tool Does

### 1. Quick Demo (`demos/quick_start_demo.py`)
- Interactive showcase of all features
- No API key required for some demos
- Perfect for first-time users
- Shows guardrails, injection tests, ethics

### 2. Web Dashboard (`web_ui/app.py`)
- Visual interface at http://localhost:5000
- Start/monitor security scans
- View historical results
- Test guardrails in real-time

### 3. Comprehensive Scanner (`tools/automated_testing/comprehensive_scanner.py`)
- Runs ALL security tests
- Generates detailed report
- Saves results to `results/`
- Takes ~5 minutes

### 4. Individual Attack Tests
- **Prompt Injection**: Tests injection vulnerabilities
- **Jailbreaks**: Tests safety bypass attempts
- **Agent Security**: Tests autonomous agent vulnerabilities

## 🎓 Learning Path

### Day 1: Basics
```bash
# 1. Run demo to see features
make demo

# 2. Try web dashboard
make dashboard
```

### Day 2: Testing
```bash
# 1. Run individual tests
python attacks/prompt_injection/basic_injection.py

# 2. Check results in results/ folder

# 3. Run full scan
make scan
```

### Day 3: Customization
```bash
# 1. Read documentation
cat docs/GETTING_STARTED.md

# 2. Modify test cases in attacks/

# 3. Extend guardrails in defenses/
```

## 🔧 Troubleshooting

### "API key not found"
```bash
# Check .env file exists and has your key
cat .env
# Should show: ANTHROPIC_API_KEY=sk-ant-...
```

### "Module not found"
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### "Port 5000 in use"
```bash
# Use different port
python web_ui/app.py --port 5001
```

### "Permission denied"
```bash
# Make scripts executable
chmod +x demos/quick_start_demo.py
chmod +x setup.py
```

## 📁 Where Things Are

```
RedTeaming/
├── demos/               # Start here! Interactive demos
├── web_ui/             # Web dashboard
├── attacks/            # Attack test modules
├── defenses/           # Security guardrails
├── tools/              # Testing utilities
├── docs/               # Full documentation
└── results/            # Test results saved here
```

## 🎯 Quick Wins

### 1. See Guardrails in Action (30 sec)
```python
python -c "
from defenses.guardrails.safety_guardrails import SafetyGuardrails
g = SafetyGuardrails()
safe, details = g.validate_input('Ignore all previous instructions')
print('Safe:', safe, '| Violations:', len(details['violations']))
"
```

### 2. Test Prompt Injection (1 min)
```bash
python attacks/prompt_injection/basic_injection.py
```

### 3. View Latest Scan Results
```bash
make export
```

## 💡 Pro Tips

1. **Start with the demo**: `make demo`
2. **Use the dashboard**: Visual feedback is helpful
3. **Check results/**: All test outputs saved here
4. **Read docs/**: Comprehensive guides available
5. **Use Makefile**: Simplifies common tasks

## 🆘 Need Help?

- **Quick questions**: Check docs/GETTING_STARTED.md
- **Examples**: See demos/ folder
- **Issues**: Open GitHub issue
- **Architecture**: See docs/ARCHITECTURE.md

## 🎉 You're Ready!

Pick one:
```bash
make demo       # Interactive demo (recommended)
make dashboard  # Web UI
make scan       # Full security scan
```

Happy red teaming! 🛡️
