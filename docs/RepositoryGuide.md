# Repository Structure Guide

This guide explains the directory layout and module responsibilities.

```
model-failover-engine/
├── .github/                            # CI/CD workflows, issue & PR templates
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
