from src.model_failover_engine.cascade.failover_chain import FailoverChainManager

def test_execute_failover_cascade():
    manager = FailoverChainManager()
    res = manager.execute_failover_cascade("gpt-4o", "Test Prompt")

    assert res.primary_model == "gpt-4o"
    assert res.resolved_model == "claude-3-5-sonnet"
    assert res.cascade_depth == 1
    assert res.status == "SUCCESS"
