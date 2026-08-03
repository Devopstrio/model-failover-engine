from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict, Any
from ..cascade.failover_chain import FailoverChainManager, FailoverExecutionResult
from ..detector.error_classifier import ErrorClassifier, ClassificationResult
from ..state.execution_context import ExecutionContextManager, SavedState

router = APIRouter()
chain_manager = FailoverChainManager()
classifier = ErrorClassifier()
context_manager = ExecutionContextManager()

class ExecuteFailoverPayload(BaseModel):
    primary_model: str = "gpt-4o"
    prompt: str = "Synthesize resilience code"

class ClassifyErrorPayload(BaseModel):
    status_code: int = 429
    error_message: str = "Rate limit exceeded"

@router.get("/health")
def health_check():
    return {"status": "healthy", "service": "model-failover-engine", "version": "1.0.0"}

@router.post("/api/v1/failover/execute", response_model=FailoverExecutionResult)
def execute_failover_cascade(payload: ExecuteFailoverPayload):
    return chain_manager.execute_failover_cascade(payload.primary_model, payload.prompt)

@router.get("/api/v1/failover/chains")
def get_failover_chains():
    return {
        "gpt-4o": ["claude-3-5-sonnet", "llama-3-70b"],
        "claude-3-5-sonnet": ["gpt-4o-mini", "amazon-titan-text"]
    }

@router.post("/api/v1/failover/classify", response_model=ClassificationResult)
def classify_inference_error(payload: ClassifyErrorPayload):
    return classifier.classify_inference_error(payload.status_code, payload.error_message)
