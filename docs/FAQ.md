# Frequently Asked Questions (FAQ)

### Q1: What is model-failover-engine?
`model-failover-engine` is an enterprise resilience engine providing automated multi-tier model failover cascades, inference error classification, and context preservation when primary AI models experience 429 rate limits or timeouts.

### Q2: How does context preservation work?
`ExecutionContextManager` retains prompt tokens and chat history in Redis retry state, passing them seamlessly to the secondary model tier (e.g. GPT-4o -> Claude 3.5 Sonnet) without losing state.

### Q3: How do I run the Pytest test suite?
Run `pytest -v tests/` in the root directory to execute all unit, integration, and API tests.
