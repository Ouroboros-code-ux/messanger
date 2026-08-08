from typing import List, Dict, Any


def run_static_check(code: str, language: str) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []
    lowered = code.lower()

    suspicious_patterns = {
        "dangerous_exec": ["eval(", "exec(", "compile(", "pickle.loads("],
        "network_call": ["requests.get(", "urllib.request", "socket.socket"],
        "sensitive_file": ["open('/etc/passwd", "open(\"/etc/passwd\"", "subprocess"]
    }

    for category, patterns in suspicious_patterns.items():
        for pattern in patterns:
            if pattern.lower() in lowered:
                findings.append(
                    {
                        "rule_id": f"{category}-{pattern}",
                        "severity": "medium" if category != "dangerous_exec" else "high",
                        "message": f"Suspicious pattern detected: {pattern}",
                        "line": None,
                        "category": category,
                    }
                )

    if language.lower() == "python" and "import os" in lowered:
        findings.append(
            {
                "rule_id": "python-os-import",
                "severity": "low",
                "message": "Operating system access imported; inspect usage for privilege abuse.",
                "line": None,
                "category": "system_access",
            }
        )

    return findings
