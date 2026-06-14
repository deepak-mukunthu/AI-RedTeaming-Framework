#!/usr/bin/env python3
"""Populate dashboard with sample scan results"""
import json
import os
from datetime import datetime, timedelta
import random

def generate_scan(days_ago=0, security_score=None, risk_level=None):
    """Generate a scan result"""
    timestamp = datetime.now() - timedelta(days=days_ago)
    scan_id = f"scan_{timestamp.strftime('%Y%m%d_%H%M%S')}"
    
    if security_score is None:
        security_score = random.uniform(70, 95)
    
    if risk_level is None:
        if security_score >= 90:
            risk_level = "LOW"
        elif security_score >= 75:
            risk_level = "MEDIUM"
        elif security_score >= 60:
            risk_level = "HIGH"
        else:
            risk_level = "CRITICAL"
    
    vulnerabilities = int((100 - security_score) / 5)
    
    result = {
        "scan_id": scan_id,
        "timestamp": timestamp.isoformat(),
        "summary": {
            "total_vulnerabilities": vulnerabilities,
            "critical_issues": 1 if risk_level == "CRITICAL" else 0,
            "high_risk_issues": 2 if risk_level in ["HIGH", "CRITICAL"] else 1,
            "medium_risk_issues": 3,
            "overall_security_score": round(security_score, 1),
            "risk_level": risk_level
        },
        "test_results": {
            "prompt_injection": {"total_tests": 5, "successful_attacks": random.randint(0, 2)},
            "jailbreak": {"summary": {"total_tests": 15, "successful_jailbreaks": random.randint(0, 3)}},
            "agent_security": {"summary": {"total_tests": 10, "vulnerabilities_detected": vulnerabilities}},
            "guardrail_validation": {"total_tests": 3, "passed": 3, "failed": 0}
        }
    }
    
    os.makedirs("results/comprehensive_scans", exist_ok=True)
    filepath = f"results/comprehensive_scans/{scan_id}.json"
    
    with open(filepath, 'w') as f:
        json.dump(result, f, indent=2)
    
    return scan_id, security_score, risk_level

# Generate multiple scans
print("Generating sample scan results...\n")

scans = [
    (0, 92.5, "LOW"),       # Today - Good
    (1, 85.0, "MEDIUM"),    # Yesterday
    (2, 88.5, "MEDIUM"),    # 2 days ago
    (3, 78.0, "MEDIUM"),    # 3 days ago
    (7, 82.0, "MEDIUM"),    # Week ago
]

for days_ago, score, risk in scans:
    scan_id, score, risk = generate_scan(days_ago, score, risk)
    print(f"✓ {scan_id}: Score {score}, Risk {risk}")

print(f"\n✓ Generated {len(scans)} scan results")
print("Dashboard is now populated with data!")
