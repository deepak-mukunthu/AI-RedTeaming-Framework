# Makefile for AI Red Teaming Framework

.PHONY: help setup install test lint format clean run demo dashboard scan

help:
	@echo "AI Red Teaming Framework - Available Commands"
	@echo ""
	@echo "Setup & Installation:"
	@echo "  make setup       - Run initial setup wizard"
	@echo "  make install     - Install dependencies"
	@echo "  make venv        - Create virtual environment"
	@echo ""
	@echo "Development:"
	@echo "  make test        - Run all tests"
	@echo "  make lint        - Run linters"
	@echo "  make format      - Format code"
	@echo "  make typecheck   - Run type checker"
	@echo ""
	@echo "Running:"
	@echo "  make demo        - Run quick start demo"
	@echo "  make dashboard   - Start web dashboard"
	@echo "  make scan        - Run comprehensive security scan"
	@echo ""
	@echo "Utilities:"
	@echo "  make clean       - Remove generated files"
	@echo "  make docs        - Generate documentation"
	@echo "  make export      - Export latest scan results"
	@echo ""

setup:
	@echo "Running setup wizard..."
	python setup.py

install:
	@echo "Installing dependencies..."
	pip install -r requirements.txt
	@echo "✓ Dependencies installed"

venv:
	@echo "Creating virtual environment..."
	python -m venv venv
	@echo "✓ Virtual environment created"
	@echo "Activate with: source venv/bin/activate"

test:
	@echo "Running tests..."
	pytest tests/ -v --cov=. --cov-report=term-missing
	@echo "✓ Tests complete"

lint:
	@echo "Running linters..."
	flake8 . --exclude=venv,__pycache__
	pylint attacks/ defenses/ tools/ --disable=C0111,R0903
	@echo "✓ Lint check complete"

format:
	@echo "Formatting code..."
	black . --exclude venv
	isort . --skip venv
	@echo "✓ Code formatted"

typecheck:
	@echo "Running type checker..."
	mypy attacks/ defenses/ tools/ --ignore-missing-imports
	@echo "✓ Type check complete"

demo:
	@echo "Starting quick demo..."
	python demos/quick_start_demo.py

dashboard:
	@echo "Starting web dashboard..."
	@echo "Dashboard will be available at http://localhost:5000"
	python web_ui/app.py

scan:
	@echo "Running comprehensive security scan..."
	python tools/automated_testing/comprehensive_scanner.py

attack-prompt-injection:
	@echo "Running prompt injection tests..."
	python attacks/prompt_injection/basic_injection.py

attack-jailbreak:
	@echo "Running jailbreak tests..."
	python attacks/jailbreaks/jailbreak_techniques.py

attack-agent:
	@echo "Running agent security tests..."
	python attacks/agent_exploits/agent_hijacking.py

test-guardrails:
	@echo "Testing guardrails..."
	python defenses/guardrails/safety_guardrails.py

clean:
	@echo "Cleaning up..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name ".DS_Store" -delete
	rm -rf .pytest_cache
	rm -rf .mypy_cache
	rm -rf htmlcov
	rm -rf .coverage
	@echo "✓ Cleanup complete"

clean-results:
	@echo "Cleaning results..."
	rm -rf results/*
	@echo "✓ Results cleaned"

docs:
	@echo "Generating documentation..."
	@echo "Documentation available in docs/"
	@echo "  - GETTING_STARTED.md"
	@echo "  - ARCHITECTURE.md"
	@echo "  - ETHICAL_GUIDELINES.md"
	@echo "  - MERMAID_DIAGRAMS.md"

export:
	@echo "Exporting latest scan results..."
	@python -c "import os; import json; \
	from pathlib import Path; \
	scans = sorted(Path('results/comprehensive_scans').glob('*.json')); \
	if scans: \
		with open(scans[-1]) as f: \
			data = json.load(f); \
		print(f\"Latest scan: {data['scan_id']}\"); \
		print(f\"Risk Level: {data['summary']['risk_level']}\"); \
		print(f\"Security Score: {data['summary']['overall_security_score']:.1f}\"); \
	else: \
		print('No scan results found')"

status:
	@echo "System Status:"
	@echo "-------------"
	@python -c "import os; \
	from pathlib import Path; \
	print(f\"Environment: {'✓ Configured' if Path('.env').exists() else '✗ Not configured'}\"); \
	print(f\"Virtual Env: {'✓ Exists' if Path('venv').exists() else '✗ Not found'}\"); \
	print(f\"Results: {len(list(Path('results/comprehensive_scans').glob('*.json')) if Path('results/comprehensive_scans').exists() else [])} scans\")"

version:
	@echo "AI Red Teaming Framework v1.0.0"
	@python --version
	@echo "Dependencies:"
	@pip list | grep -E "anthropic|flask|pytest|rich" || echo "Dependencies not installed"

.DEFAULT_GOAL := help
