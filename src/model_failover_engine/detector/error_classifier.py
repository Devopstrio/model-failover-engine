from pydantic import BaseModel

class ClassificationResult(BaseModel):
    error_code: int
    error_type: str
    should_trigger_failover: bool
    recommended_backoff_ms: int

class ErrorClassifier:
    def classify_inference_error(self, status_code: int = 429, error_message: str = "Rate limit exceeded") -> ClassificationResult:
        """
        Classifies inference HTTP errors and determines whether to trigger immediate model failover cascade.
        """
        should_failover = status_code in [429, 500, 502, 503, 504]
        return ClassificationResult(
            error_code=status_code,
            error_type="RATE_LIMIT" if status_code == 429 else "UPSTREAM_TIMEOUT",
            should_trigger_failover=should_failover,
            recommended_backoff_ms=500 if should_failover else 0
        )
