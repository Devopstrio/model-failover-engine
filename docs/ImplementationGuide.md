# Enterprise Model Failover Engine Implementation Guide

This guide details how to integrate and use the `model-failover-engine` Python SDK.

## 1. Execute Multi-Tier Model Failover Cascade

```python
from model_failover_engine import FailoverChainManager

manager = FailoverChainManager()
res = manager.execute_failover_cascade("gpt-4o", prompt="Synthesize code")
print(f"Primary: {res.primary_model} | Resolved Tier: {res.resolved_model} | Cascade Depth: {res.cascade_depth}")
```

## 2. Classify Upstream Inference Error

```python
from model_failover_engine import ErrorClassifier

classifier = ErrorClassifier()
result = classifier.classify_inference_error(429, "Rate limit exceeded")
print(f"Code: {result.error_code} | Failover Needed: {result.should_trigger_failover} | Backoff: {result.recommended_backoff_ms}ms")
```

## 3. Preserve Context History Across Failover Tiers

```python
from model_failover_engine import ExecutionContextManager

ctx_mgr = ExecutionContextManager()
state = ctx_mgr.preserve_execution_state("sess-9982", "System prompt text...")
print(f"Session: {state.session_id} | Preserved Tokens: {state.preserved_token_count}")
```
