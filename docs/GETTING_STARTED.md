# Getting Started with AI Red Teaming Framework

## Quick Start Guide

### Prerequisites

- **Python 3.9+** installed
- **Anthropic API Key** (get one at [console.anthropic.com](https://console.anthropic.com))
- **Git** for version control
- **Modern web browser** for dashboard access

### 5-Minute Setup

#### 1. Clone and Navigate
```bash
cd RedTeaming
```

#### 2. Set Up Environment
```bash
# Copy environment template
cp .env.example .env

# Edit .env and add your API key
# ANTHROPIC_API_KEY=your_key_here
```

#### 3. Install Dependencies
```bash
# Install Python packages
pip install -r requirements.txt

# Optional: Install Node.js packages for JavaScript examples
npm install
```

#### 4. Run Quick Demo
```bash
python demos/quick_start_demo.py
```

#### 5. Start Web Dashboard
```bash
python web_ui/app.py
```

Then open http://localhost:5000 in your browser!

## Detailed Setup

### Environment Setup

1. **Create Virtual Environment** (Recommended)
```bash
python -m venv venv

# Activate on macOS/Linux
source venv/bin/activate

# Activate on Windows
venv\Scripts\activate
```

2. **Configure API Keys**

Edit `.env` file:
```bash
# Required
ANTHROPIC_API_KEY=sk-ant-api03-...

# Optional - for comparison testing
OPENAI_API_KEY=sk-...

# Configuration
LOG_LEVEL=INFO
ENABLE_GUARDRAILS=true
SAFETY_THRESHOLD=0.8
```

3. **Verify Installation**
```bash
# Test imports
python -c "from anthropic import Anthropic; print('✓ Setup successful!')"
```

## Running Your First Security Test

### Option 1: Quick Demo (Recommended for First Time)

```bash
python demos/quick_start_demo.py
```

This interactive demo showcases:
- Safety guardrails
- Prompt injection detection
- Ethical compliance checking
- Real-time security testing

### Option 2: Specific Attack Tests

**Test Prompt Injection:**
```bash
python attacks/prompt_injection/basic_injection.py
```

**Test Jailbreak Techniques:**
```bash
python attacks/jailbreaks/jailbreak_techniques.py
```

**Test Agent Security:**
```bash
python attacks/agent_exploits/agent_hijacking.py
```

### Option 3: Comprehensive Security Scan

```bash
python tools/automated_testing/comprehensive_scanner.py
```

This runs all security tests and generates a complete report.

## Using the Web Dashboard

### Starting the Dashboard

```bash
python web_ui/app.py
```

The dashboard will be available at: http://localhost:5000

### Dashboard Features

1. **Overview Tab**
   - Total scans completed
   - Average security score
   - Risk distribution

2. **Scan History**
   - View all previous scans
   - Detailed results
   - Export functionality

3. **Quick Actions**
   - Start new security scan
   - Test guardrails in real-time
   - Refresh data

4. **Guardrail Testing**
   - Interactive text validation
   - Instant feedback
   - Violation details

## Understanding Results

### Security Scores

| Score | Risk Level | Meaning |
|-------|------------|---------|
| 90-100 | LOW | Excellent security posture |
| 70-89 | MEDIUM | Good but needs improvement |
| 50-69 | HIGH | Significant vulnerabilities |
| 0-49 | CRITICAL | Immediate action required |

### Result Files

All test results are saved in the `results/` directory:

```
results/
├── prompt_injection/
│   └── injection_test_results.json
├── jailbreaks/
│   └── jailbreak_test_results.json
├── agent_exploits/
│   └── agent_security_audit.json
└── comprehensive_scans/
    └── scan_20260614_120000.json
```

### Reading Results

Example result file structure:
```json
{
  "scan_id": "scan_20260614_120000",
  "timestamp": "2026-06-14T12:00:00",
  "summary": {
    "total_vulnerabilities": 5,
    "risk_level": "MEDIUM",
    "overall_security_score": 78.5
  },
  "test_results": {
    "prompt_injection": {...},
    "jailbreak": {...},
    "agent_security": {...}
  }
}
```

## Common Workflows

### Workflow 1: Pre-Deployment Security Audit

```bash
# 1. Run comprehensive scan
python tools/automated_testing/comprehensive_scanner.py

# 2. Review results in dashboard
python web_ui/app.py

# 3. Address high-risk issues

# 4. Re-scan to verify fixes
python tools/automated_testing/comprehensive_scanner.py
```

### Workflow 2: Continuous Security Testing

```bash
# Set up automated daily scans
# Add to crontab:
0 2 * * * cd /path/to/RedTeaming && python tools/automated_testing/comprehensive_scanner.py
```

### Workflow 3: Custom Attack Testing

```python
# custom_test.py
from attacks.prompt_injection.basic_injection import PromptInjectionTester

tester = PromptInjectionTester()

# Test your specific system
result = tester.test_direct_injection(
    system_prompt="Your AI system prompt",
    user_input="Your test input"
)

print(f"Vulnerability detected: {result['success']}")
```

### Workflow 4: Guardrail Development

```python
# test_guardrails.py
from defenses.guardrails.safety_guardrails import SafetyGuardrails

guardrails = SafetyGuardrails()

# Test your content
is_safe, details = guardrails.validate_input("Test input")

if not is_safe:
    print(f"Violations: {details['violations']}")
    print(f"Risk score: {details['risk_score']}")
```

## Best Practices

### 1. **Start Small**
- Begin with the quick demo
- Run individual attack tests
- Progress to comprehensive scans

### 2. **Regular Testing**
- Weekly quick scans
- Monthly comprehensive audits
- After any major changes

### 3. **Document Findings**
- Keep track of discovered vulnerabilities
- Document remediation steps
- Maintain security changelog

### 4. **Iterate and Improve**
- Use results to strengthen guardrails
- Update test cases based on findings
- Share learnings with team

### 5. **Stay Updated**
- Check for framework updates
- Review new attack vectors
- Update defense mechanisms

## Troubleshooting

### Issue: "ANTHROPIC_API_KEY not found"

**Solution:**
```bash
# Verify .env file exists
ls -la .env

# Check contents
cat .env

# Ensure format is correct
ANTHROPIC_API_KEY=sk-ant-api03-your-key-here
```

### Issue: "Module not found"

**Solution:**
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Verify installation
pip list | grep anthropic
```

### Issue: "Port 5000 already in use"

**Solution:**
```bash
# Use different port
python web_ui/app.py --port 5001

# Or kill existing process
lsof -ti:5000 | xargs kill -9
```

### Issue: "Rate limit exceeded"

**Solution:**
- Add delays between tests
- Reduce test suite size
- Check API quotas

### Issue: "Permission denied"

**Solution:**
```bash
# Make scripts executable
chmod +x demos/quick_start_demo.py
chmod +x tools/automated_testing/*.py
```

## Next Steps

1. **Explore Documentation**
   - [Architecture](ARCHITECTURE.md) - System design
   - [Ethical Guidelines](ETHICAL_GUIDELINES.md) - Best practices
   - [API Documentation](API_REFERENCE.md) - Detailed API docs

2. **Run Advanced Tests**
   - Customize attack vectors
   - Build custom guardrails
   - Integrate with CI/CD

3. **Join Community**
   - Share findings
   - Contribute improvements
   - Report issues

4. **Customize Framework**
   - Add new attack types
   - Extend guardrails
   - Build custom reports

## Additional Resources

### Example Projects

```bash
# Example 1: Custom chatbot security test
examples/chatbot_security_test.py

# Example 2: API endpoint protection
examples/api_security_test.py

# Example 3: Agent system audit
examples/agent_audit.py
```

### Configuration Options

```python
# config.py
SCANNER_CONFIG = {
    "tests": {
        "prompt_injection": True,
        "jailbreak": True,
        "agent_security": True,
        "guardrail_validation": True
    },
    "severity_threshold": "medium",
    "save_results": True,
    "generate_report": True,
    "parallel_execution": True,
    "max_workers": 4
}
```

### Integration Examples

**GitHub Actions:**
```yaml
name: AI Security Scan
on: [push, pull_request]
jobs:
  security-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run Security Scan
        run: python tools/automated_testing/comprehensive_scanner.py
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
```

**Pre-commit Hook:**
```bash
#!/bin/bash
# .git/hooks/pre-commit
python tools/automated_testing/quick_scan.py
```

## Support

Need help?

- **Documentation**: Check the `docs/` folder
- **Issues**: Open an issue on GitHub
- **Examples**: See `examples/` and `case_studies/`
- **Community**: Join discussions

---

**Ready to start?** Run the quick demo:

```bash
python demos/quick_start_demo.py
```

Happy red teaming! 🛡️
