<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90"/>

<h1>model-failover-engine</h1>

<p><strong>Enterprise Model Failover, Degradation Cascade & Inference Resilience Engine</strong></p>

[![Build Status](https://img.shields.io/badge/Build-Passing-10B981?style=flat-square)](https://devopstrio.co.uk)
[![Python Version](https://img.shields.io/badge/Python-3.11%2B-3776AB.svg?style=flat-square)](https://python.org)
[![Model Failover](https://img.shields.io/badge/Model-Failover-8B5CF6?style=flat-square)](https://devopstrio.co.uk)
[![Terraform](https://img.shields.io/badge/IaC-OpenTofu_1.8.5-FF5733?style=flat-square)](https://opentofu.org)

</div>

---

## Executive Summary

The **model-failover-engine** repository provides a high-availability AI model failover and degradation cascade engine for enterprise AI microservices. It detects downstream model inference errors (rate limits, timeouts, model unavailability, context window errors) and cascades requests through secondary model tiers (e.g., GPT-4o -> Claude 3.5 Sonnet -> Llama 3 70B) while preserving prompt tokens and execution context state.

## Business Problem

Production AI microservices relying on single-tier model endpoints experience crippling downtime during upstream provider degradation:
- **Cascading Microservice Outages**: Sudden HTTP 429 rate limit spikes or 5xx provider timeouts break agent workflows.
- **Lost Execution State**: Hard-restarting inference requests drops chat context, requiring full user re-prompting.
- **Unmanaged Service Degradation**: Lack of automated fallback tiers forces application teams to manage manual error handling logic.

## Business Value

- **Zero-Downtime Resilience**: Automatic multi-tier failover cascade ensuring continuous application availability.
- **Execution Context Preservation**: Seamless prompt token and chat state retention across secondary model tiers.
- **Intelligent Error Classification**: Real-time inspection of HTTP status codes to determine instant vs backoff failover triggers.

## Architecture

![Architecture Diagram](images/architecture_drawio.png)

### High-Level Execution Sequence

```mermaid
graph TD
    InboundPrompt["Inference Gateway / Agent Prompt"] --> FailoverChain["Failover Chain Manager"]
    FailoverChain --> ErrorClassifier["Inference Error Classifier"]
    FailoverChain --> ContextManager["Execution Context Preservation & Redis State"]
    ErrorClassifier --> ModelCascade["Multi-Tier Model Cascade: Primary -> Secondary -> Fallback"]
```

## Core Components

- **Failover Chain Manager (`src/model_failover_engine/cascade/failover_chain.py`)**: Multi-tier model cascade orchestrator.
- **Error Classifier (`src/model_failover_engine/detector/error_classifier.py`)**: Inference HTTP status code inspector.
- **Execution Context Manager (`src/model_failover_engine/state/execution_context.py`)**: Redis prompt state preservation engine.
- **Settings Configuration (`src/model_failover_engine/config/settings.py`)**: Cascade depth and retry timeout manager.
- **FastAPI Async Engine API (`src/model_failover_engine/api/routes.py`)**: REST endpoints for cascade execution, chain inspection, and error classification.

## Repository Structure

```
model-failover-engine/
├── .github/                            # CI/CD workflows, issue & PR templates, CODEOWNERS
├── architecture/                       # Mermaid sequence flow diagrams
├── deployment/                         # Kubernetes manifests & Kustomize environment overlays
├── docs/                               # Enterprise architectural, deployment, & operational guides
├── examples/                           # Real-world request/response JSON payloads
├── images/                             # High-resolution architecture & workflow diagrams
├── src/model_failover_engine/          # Python Failover source (api, cascade, config, detector, state)
├── terraform/                          # Multi-cloud OpenTofu / Terraform IaC modules (alert_notifiers, failover_broker, network, retry_state)
├── tests/                              # Unit, integration, and API test suites
├── Dockerfile                          # Container build specification
├── docker-compose.yml                  # Multi-container local orchestration
├── pyproject.toml                      # PEP 621 package configuration
└── README.md                           # Accelerator documentation manual
```

## Capabilities

- **Multi-Tier Degradation Cascades**: Primary -> Secondary -> Tertiary model fallback routes.
- **Stateful Context Retention**: Redis-backed prompt history preservation across model provider transitions.
- **Inference Error Classification**: Automated distinction between rate-limiting, timeout, and context overflow errors.
- **Multi-Cloud IaC Automation**: OpenTofu and Terraform modules for AWS ALB, ElastiCache Redis, CloudWatch alarms, and VPC.

## Technology Stack

- **Core Failover Engine**: Python 3.11+, FastAPI 0.110+, Pydantic v2
- **Infrastructure as Code**: OpenTofu 1.8.5 / Terraform 1.6+
- **Containerization**: Docker, Docker Compose, Kubernetes 1.28+
- **Quality Assurance**: Pytest 8.0+, GitHub Actions CI

## Implementation

```bash
# Clone repository
git clone https://github.com/Devopstrio/model-failover-engine.git
cd model-failover-engine

# Install in editable mode
pip install -e .[dev]

# Run automated unit and integration tests
pytest -v tests/
```

## Deployment

### OpenTofu / Terraform Provisioning

```bash
cd terraform
tofu init
tofu plan
tofu apply -auto-approve
```

### Kubernetes Kustomize Deployment

```bash
kubectl apply -k deployment/kubernetes/overlays/prod/
```

## API Reference

- `GET /health` &mdash; Returns model failover engine health status and version.
- `POST /api/v1/failover/execute` &mdash; Executes multi-tier failover cascade for requested model.
- `GET /api/v1/failover/chains` &mdash; Returns active model failover cascade configuration mappings.
- `POST /api/v1/failover/classify` &mdash; Classifies inference HTTP errors for failover eligibility.

## Examples

- [`examples/failover-cascade/`](examples/failover-cascade/) &mdash; Failover cascade payload
- [`examples/chain-config/`](examples/chain-config/) &mdash; Chain configuration payload
- [`examples/failover-history/`](examples/failover-history/) &mdash; Failover history payload

## Security

Refer to [`SECURITY.md`](SECURITY.md) for reporting security vulnerabilities. API keys and session state tokens are isolated via Redis TLS encryption and AWS Secrets Manager.

## Observability

The platform exports CloudWatch metric alarms (`FailoverTriggerCount`) to notify SRE teams when failover cascade activations exceed threshold limits.

## Scalability

Horizontal pod autoscaling (HPA) overlays scale failover broker pods dynamically based on inbound inference request volume.

## Multi-cloud Strategy

Infrastructure blueprints support AWS ALB & ElastiCache deployment with modular extensions for Azure Traffic Manager and GCP Cloud Endpoints.

## Roadmap

See [`docs/Roadmap.md`](docs/Roadmap.md) for upcoming milestones including automated prompt truncation and semantic similarity validation post-failover.

## Contribution

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) for community standards and contribution workflows.

---

<div align="center">
© 2026 Devopstrio — Engineering the Autonomous Enterprise.
</div>
