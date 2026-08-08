from fastapi import APIRouter, HTTPException

from app.models.schemas import InspectionRequest, InspectionResponse
from app.services.static_checker import run_static_check
from app.services.sandbox_engine import run_sandbox_scan
from app.services.ml_engine import score_threats
from app.services.threat_evaluator import evaluate_threats

router = APIRouter(tags=["inspection"])


@router.post("/inspect", response_model=InspectionResponse)
async def inspect_code(payload: InspectionRequest):
    try:
        static_findings = run_static_check(payload.code, payload.language)
        sandbox_result = run_sandbox_scan(payload.code, payload.language)
        ml_score = score_threats(payload.code, static_findings, sandbox_result)
        threat_summary = evaluate_threats(
            file_name=payload.file_name,
            language=payload.language,
            static_findings=static_findings,
            sandbox_result=sandbox_result,
            ml_score=ml_score,
        )

        return InspectionResponse(
            file_name=payload.file_name,
            language=payload.language,
            risk_level=threat_summary["risk_level"],
            threat_score=threat_summary["threat_score"],
            findings=threat_summary["findings"],
            sandbox=sandbox_result,
            summary=threat_summary["summary"],
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Inspection failed: {str(exc)}") from exc
