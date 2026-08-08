from typing import List, Dict, Any

from app.models.schemas import Finding


def evaluate_threats(file_name: str, language: str, static_findings: List[Dict[str, Any]], sandbox_result: Any, ml_score: int) -> Dict[str, Any]:
    findings = [
        Finding(
            rule_id=item["rule_id"],
            severity=item["severity"],
            message=item["message"],
            line=item.get("line"),
            category=item["category"],
        )
        for item in static_findings
    ]

    threat_score = max(ml_score, min(sandbox_result.risk_score + len(findings) * 10, 100))

    if threat_score >= 75:
        risk_level = "critical"
    elif threat_score >= 45:
        risk_level = "high"
    elif threat_score >= 20:
        risk_level = "medium"
    else:
        risk_level = "low"

    summary = (
        f"{file_name} ({language}) was evaluated as {risk_level} risk with a threat score of {threat_score}. "
        f"{len(findings)} suspicious findings and sandbox analysis were considered."
    )

    return {
        "risk_level": risk_level,
        "threat_score": threat_score,
        "findings": findings,
        "summary": summary,
    }
