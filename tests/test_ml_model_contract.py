from app.services.ml_engine import DecisionEngine


def test_ml_engine_has_random_forest_contract():
    engine = DecisionEngine()

    payload = {
        "source": "python",
        "file_name": "sample.py",
        "code_length": 100,
        "static_findings": 2,
        "suspicious_tokens": 1,
        "sandbox_risk": 50,
    }

    result = engine.predict(payload)

    assert 0 <= result <= 100
    assert engine.model_name == "random_forest"
