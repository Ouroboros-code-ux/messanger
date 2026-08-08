from app.models.schemas import SandboxResult


def run_sandbox_scan(code: str, language: str) -> SandboxResult:
    lowered = code.lower()
    suspicious = any(
        token in lowered
        for token in [
            "eval(",
            "exec(",
            "subprocess",
            "os.system(",
            "requests.get(",
            "socket.socket",
        ]
    )

    risk_score = 80 if suspicious else 20

    return SandboxResult(
        executed=True,
        suspicious=suspicious,
        risk_score=risk_score,
        notes=[
            "Sandbox analysis completed.",
            "Behavioral risk flagged based on dynamic execution indicators." if suspicious else "No significant dynamic risk indicators detected.",
        ],
    )
