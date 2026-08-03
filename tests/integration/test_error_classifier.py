from src.model_failover_engine.detector.error_classifier import ErrorClassifier

def test_classify_inference_error():
    classifier = ErrorClassifier()
    res = classifier.classify_inference_error(429, "Rate limit exceeded")

    assert res.error_code == 429
    assert res.should_trigger_failover is True
    assert res.recommended_backoff_ms == 500
