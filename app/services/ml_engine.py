import os
from typing import Any, Dict, List, Optional


class DecisionEngine:
    """Small adapter around a future Random Forest classifier.

    The real Random Forest artifact should be generated separately by the ML
    teammate and placed at the path described by RF_MODEL_PATH. Until that file
    exists, the engine exposes a deterministic fallback estimator so the API can
    continue to return a 0-100 threat score.
    """

    def __init__(self, model_path: Optional[str] = None):
        self.model_name = "random_forest"
        self.model_path = model_path or os.getenv("RF_MODEL_PATH", "")
        self._model = None

    def load_model(self) -> Optional[Any]:
        if not self.model_path:
            return None

        try:
            import joblib

            self._model = joblib.load(self.model_path)
        except Exception:
            self._model = None

        return self._model

    @staticmethod
    def _feature_payload(payload: Dict[str, Any]) -> List[float]:
        return [
            float(payload.get("code_length", 0)),
            float(payload.get("static_findings", 0)),
            float(payload.get("suspicious_tokens", 0)),
            float(payload.get("sandbox_risk", 0)),
        ]

    def predict(self, payload: Dict[str, Any]) -> int:
        """Return a model score in the 0..100 range.

        When a trained Random Forest artifact is present, the probability for the
        hostile class is projected into the score domain. Otherwise, a legacy
        heuristic fallback keeps the API stable.
        """
        if self._model is None and self.model_path:
            self.load_model()

        if self._model is not None:
            try:
                features = self._feature_payload(payload)
                model_prediction = self._model.predict([features])[0]
                if isinstance(model_prediction, (list, tuple)):
                    return min(100, max(0, int(round(float(model_prediction[0])) * 100)))

                score = float(model_prediction)
                if 0 <= score <= 1:
                    return min(100, max(0, int(round(score * 100))))

                return min(100, max(0, int(round(score))))
            except Exception:
                pass

        return self._fallback_score(payload)

    def _fallback_score(self, payload: Dict[str, Any]) -> int:
        static_findings = int(payload.get("static_findings", 0))
        sandbox_risk = int(payload.get("sandbox_risk", 0))
        suspicious_tokens = int(payload.get("suspicious_tokens", 0))

        score = min(static_findings * 12, 50)
        score += min(suspicious_tokens * 10, 20)
        score += min(sandbox_risk, 30)
        score = min(score, 100)
        return int(score)


def score_threats(code: str, static_findings: List[Dict[str, Any]], sandbox_result: Any) -> int:
    """Compatibility entry point for the inspection service.

    The old placeholder formula is still valid, but it now delegates to the
    Random Forest adapter contract so the vector can be swapped for a real model
    later without changing the public API signature.
    """
    engine = DecisionEngine()
    feature_payload = {
        "code_length": len(code),
        "static_findings": len(static_findings),
        "suspicious_tokens": sum(
            1
            for finding in static_findings
            if finding.get("severity", "").lower() in {"high", "medium"}
        ),
        "sandbox_risk": int(getattr(sandbox_result, "risk_score", 0)),
    }
    return engine.predict(feature_payload)
