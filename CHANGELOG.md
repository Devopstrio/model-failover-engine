# Changelog

All notable changes to the **model-failover-engine** platform are documented in this file.

## [1.0.0] - 2026-08-03

### Added
- Multi-Tier Model Failover Cascade Manager (`src/model_failover_engine/cascade/failover_chain.py`).
- Inference Error & Status Classifier (`src/model_failover_engine/detector/error_classifier.py`).
- Execution Context Preservation State Engine (`src/model_failover_engine/state/execution_context.py`).
- Modular OpenTofu / Terraform IaC blueprints (`terraform/modules/failover_broker`, `retry_state`, `alert_notifiers`, `network`).
- Kubernetes Kustomize base and environment overlays (`deployment/kubernetes/`).
- Comprehensive Pytest test suite (`tests/`).
- Complete enterprise documentation suite (`docs/`).
