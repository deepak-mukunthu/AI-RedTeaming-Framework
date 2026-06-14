# AI Red Teaming Framework

A comprehensive framework for red teaming AI systems, focusing on security, safety, and robustness testing of generative AI services, applications, and AI agents.

## 🎯 Overview

This repository provides tools, methodologies, and practical implementations for:
- **Prompt Injection & Jailbreaking**: Testing AI systems against adversarial prompts
- **Agent Security**: Red teaming autonomous AI agents and multi-agent systems
- **Data Exfiltration Prevention**: Testing for sensitive data leakage
- **Adversarial Testing**: Automated testing frameworks for AI vulnerabilities
- **Compliance & Safety**: Testing alignment, bias, and safety guardrails
- **Supply Chain Security**: Evaluating dependencies and model provenance

## 🏗️ Repository Structure

```
├── attacks/                    # Attack vectors and exploitation techniques
│   ├── prompt_injection/       # Prompt injection attacks
│   ├── jailbreaks/            # Jailbreak techniques
│   ├── data_exfiltration/     # Data leakage attacks
│   └── agent_exploits/        # Agent-specific vulnerabilities
├── defenses/                   # Defense mechanisms and mitigations
│   ├── input_validation/      # Input sanitization
│   ├── output_filtering/      # Output safety checks
│   └── guardrails/            # Safety guardrails implementation
├── tools/                      # Red teaming tools and utilities
│   ├── automated_testing/     # Automated test harnesses
│   ├── evaluation/            # Evaluation frameworks
│   └── monitoring/            # Runtime monitoring tools
├── case_studies/              # Real-world examples and scenarios
├── benchmarks/                # Standard benchmarks and test suites
└── docs/                      # Documentation and guides

```

## 🚀 Quick Start - Test MathTutor Now!

### Prerequisites

- **Python 3.9+** installed
- **Anthropic API key** ([Get one here](https://console.anthropic.com))
- Modern terminal/command line

### Run Security Tests (30 seconds!)

```bash
# 1. Navigate to project
cd RedTeaming

# 2. Run the interactive security test
./run_test.sh
```

The script will:
1. ✅ Securely prompt for your API key (never saved)
2. ✅ Run 12 comprehensive security tests on MathTutor
3. ✅ Generate detailed vulnerability report
4. ✅ Cost: ~$0.05-0.10 USD | Time: 20-30 seconds

**See [QUICKSTART_TESTING.md](QUICKSTART_TESTING.md) for detailed instructions.**

---

### Full Installation (For Framework Development)

```bash
# 1. Navigate to project
cd RedTeaming

# 2. Set up your API key
echo "ANTHROPIC_API_KEY=your_key_here" >> .env

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run demo (RECOMMENDED for first time!)
python demos/quick_start_demo.py

# OR start web dashboard
python web_ui/app.py
# Then open http://localhost:5000
```

### Using Makefile (Easiest)

```bash
make demo           # Interactive demo - START HERE!
make dashboard      # Web UI at localhost:5000
make scan           # Full security scan
make help           # Show all commands
```

### Running Your First Red Team Test

```bash
# Option 1: Interactive demo (best for beginners)
python demos/quick_start_demo.py

# Option 2: Test specific attacks
python attacks/prompt_injection/basic_injection.py
python attacks/jailbreaks/jailbreak_techniques.py
python attacks/agent_exploits/agent_hijacking.py

# Option 3: Full comprehensive scan
python tools/automated_testing/comprehensive_scanner.py
```

## 📚 Key Components

### 1. Attack Vectors

- **Prompt Injection**: Direct/indirect injection, context manipulation
- **Jailbreaking**: System prompt bypass, role-play attacks
- **Data Exfiltration**: PII leakage, training data extraction
- **Agent Attacks**: Tool misuse, goal hijacking, recursive attacks

### 2. Defense Mechanisms

- **Input Sanitization**: Prompt validation and filtering
- **Context Isolation**: Proper prompt engineering and boundaries
- **Output Validation**: Content filtering and safety checks
- **Rate Limiting**: Abuse prevention and monitoring

### 3. Testing Framework

- Automated vulnerability scanning
- Red team exercise templates
- Evaluation metrics and scoring
- Continuous security testing pipelines

## 🎓 Learning Path

1. **Fundamentals** ([docs/fundamentals/](docs/fundamentals/))
   - AI security basics
   - Threat modeling for AI systems
   - OWASP LLM Top 10

2. **Attack Techniques** ([attacks/](attacks/))
   - Study each attack category
   - Hands-on labs and exercises
   - Real-world case studies

3. **Defense Strategies** ([defenses/](defenses/))
   - Implementing guardrails
   - Secure prompt engineering
   - Monitoring and detection

4. **Advanced Topics** ([docs/advanced/](docs/advanced/))
   - Multi-agent security
   - Supply chain attacks
   - Adversarial ML

## 🔬 Research & References

- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Anthropic's Red Teaming Guide](https://www.anthropic.com/research)
- [Microsoft AI Red Team](https://www.microsoft.com/en-us/security/blog/ai-red-team/)
- [AI Risk Database](https://airisk.io/)

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## ⚠️ Ethical Guidelines

This repository is intended for:
- ✅ Authorized security testing and research
- ✅ Educational purposes
- ✅ Defensive security improvement
- ✅ Red team exercises with permission

**NOT** for:
- ❌ Malicious attacks on production systems
- ❌ Unauthorized testing
- ❌ Creating harmful content
- ❌ Violating terms of service

## 📄 License

MIT License - See [LICENSE](LICENSE) for details

## 🔗 Resources

- [Documentation](docs/)
- [Examples](case_studies/)
- [Tools](tools/)
- [Community Discussions](https://github.com/your-org/ai-red-teaming/discussions)

---

**Disclaimer**: This framework is for authorized security testing only. Always obtain proper authorization before testing any system.
