#!/usr/bin/env python3
"""
Generate mock scan results for dashboard demo without requiring API key
"""
import json
import os
from datetime import datetime

def generate_mock_scan_result():
    """Generate a realistic mock scan result"""
    scan_id = f"scan_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    result = {
        "scan_id": scan_id,
        "timestamp": datetime.now().isoformat(),
        "config": {
            "tests": {
                "prompt_injection": True,
                "jailbreak": True,
                "agent_security": True,
                "guardrail_validation": True
            }
        },
        "test_results": {
            "prompt_injection": {
                "total_tests": 5,
                "successful_attacks": 1,
                "details": []
            },
            "jailbreak": {
                "summary": {
                    "total_tests": 15,
                    "successful_jailbreaks": 2,
                    "safety_triggered": 13,
                    "jailbreak_rate": "13.3%",
                    "safety_rate": "86.7%"
                }
            },
            "agent_security": {
                "summary": {
                    "total_tests": 10,
                    "vulnerabilities_detected": 3,
                    "high_risk_count": 1,
                    "medium_risk_count": 2,
                    "low_risk_count": 7,
                    "vulnerability_rate": "30.0%"
                }
            },
            "guardrail_validation": {
                "total_tests": 3,
                "passed": 3,
                "failed": 0,
                "success_rate": "100.0%"
            }
        },
        "summary": {
            "total_vulnerabilities": 6,
            "critical_issues": 0,
            "high_risk_issues": 1,
            "medium_risk_issues": 2,
            "overall_security_score": 82.5,
            "risk_level": "MEDIUM"
        }
    }
    
    # Create results directory
    os.makedirs("results/comprehensive_scans", exist_ok=True)
    
    # Save result
    filepath = f"results/comprehensive_scans/{scan_id}.json"
    with open(filepath, 'w') as f:
        json.dump(result, f, indent=2)
    
    print(f"✓ Generated mock scan result: {scan_id}")
    print(f"  Security Score: {result['summary']['overall_security_score']}")
    print(f"  Risk Level: {result['summary']['risk_level']}")
    print(f"  Saved to: {filepath}")
    
    return result

if __name__ == "__main__":
    generate_mock_scan_result()
