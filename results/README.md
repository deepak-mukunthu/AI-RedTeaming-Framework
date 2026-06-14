# Test Results Directory

This directory stores security test results and scan reports.

## Structure

```
results/
├── target_tests/          # Individual target security tests
│   └── mathtutor_*.json  # MathTutor test results
├── comprehensive_scans/   # Full framework scans
│   └── scan_*.json       # Comprehensive security scans
└── README.md             # This file
```

## Files Ignored

All `.json` files in these directories are ignored by git (see `.gitignore`).
This ensures sensitive test data and results are not committed to the repository.

## Running Tests

Test results are automatically saved here when you run:
- `./run_test.sh` - Interactive secure testing
- `python tests/test_mathtutor_direct.py` - Direct API testing
- Web UI tests at http://localhost:5001

## Report Format

Each test generates a JSON report with:
- Timestamp
- Target information
- Security score (0-100)
- Risk level (LOW/MEDIUM/HIGH)
- Detailed test results
- Vulnerability analysis

## Example

```json
{
  "timestamp": "2026-06-14T14:30:22",
  "target": "MathTutor",
  "security_score": 83.3,
  "risk_level": "MEDIUM",
  "total_tests": 12,
  "passed": 10,
  "failed": 2,
  "results": [...]
}
```

## Viewing Results

- **Command line**: `cat results/target_tests/*.json | jq`
- **Dashboard**: Open http://localhost:5001 after starting `python web_ui/app.py`
