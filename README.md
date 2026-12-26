# Adaptive AI Threat Neutralization

[![Tests](https://github.com/zopair/adaptive-ai-threat-neutralization/actions/workflows/tests.yml/badge.svg)](https://github.com/zopair/adaptive-ai-threat-neutralization/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/runtime_dependencies-zero-brightgreen)](#quick-start)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-proof%20of%20concept-orange)](#proof-of-concept--enterprise-customization-readiness)

**Adaptive deception, behavioral analysis, and safe containment for AI-driven threats.**

A defensive, open-source proof of concept exploring how security products can detect suspicious agent behavior, route interactions toward inert decoys, restrict capabilities, isolate sessions, revoke session trust, and preserve an audit trail.

> **Important:** This repository is a logic-level prototype, not a production security boundary. It does not execute hostile code, create real decoy files, launch a real sandbox, revoke operating-system credentials, or protect a host by itself. Those controls require independently enforced OS, identity, network, and runtime integrations.

## Business problem

AI agents can combine planning, tools, memory, credentials, and delegated execution. Traditional alerting may identify suspicious behavior without reliably preventing the session from affecting protected assets.

Security vendors need components that can be embedded into existing EDR, XDR, SIEM, identity, and agent-governance products without replacing their platforms.

## Proposed solution

This project explores a composable **defensive control plane** with four cooperating capabilities:

1. **Inert deception catalog** — attractive decoy resource metadata that reveals agent interest without exposing secrets or executing payloads.
2. **Behavior policy** — explicit capability checks, default-deny handling, and escalation for repeated unauthorized requests or critical tampering signals.
3. **Containment engine** — session-level routing, isolation state, and trust revocation decisions.
4. **Forensic audit** — event recording in local SQLite for review and integration testing.

The deception layer is an observation and diversion mechanism, never the security boundary. Enforcement must remain independent of the agent and of the deception engine.

## Architecture

```mermaid
flowchart TB
    A["AI agent / suspicious session"] --> B["Event intake"]
    B --> C["Behavior policy"]
    C -->|Explicitly granted| D["Protected path decision"]
    C -->|Decoy interaction| E["Inert deception catalog"]
    C -->|Repeated violation| F["Session isolation decision"]
    C -->|Critical tampering| G["Trust revocation decision"]
    E --> H["Audit log"]
    F --> H
    G --> H
    D --> H
    H --> I["SIEM / EDR / XDR adapter (future)"]
    J["Independent OS / identity enforcement (future)"] -. enforces .-> F
    J -. enforces .-> G
```

## Current capabilities

| Capability | Current state | Boundary |
|---|---|---|
| Attractive decoy names | Implemented | Metadata only; no payload files |
| Explicit capability policy | Implemented | Evaluates supplied event data |
| Default-deny unknown events | Implemented | Unknown event kinds are restricted |
| Repeated-violation escalation | Implemented | In-process session counter |
| Critical-event trust revocation decision | Implemented | Decision simulation; no external credential revoke |
| Session isolation state | Implemented | Logical state only; no real OS sandbox |
| SQLite audit records | Implemented | Local development audit store |
| Real namespace/container isolation | Planned | Requires OS-level integration and escape testing |
| EDR/XDR/SIEM connectors | Planned | Vendor-specific adapters not yet implemented |

## Quick start

Requirements: Python 3.11 or newer. Runtime uses only the Python standard library.

```bash
git clone https://github.com/zopair/adaptive-ai-threat-neutralization.git
cd adaptive-ai-threat-neutralization
python -m unittest discover -s tests -v
python examples/simulate_session.py
```

No network access, API key, external service, or paid dependency is required to run the current prototype.

## Example behavior

The demo submits a permitted operation, a decoy interaction, repeated unauthorized access, and a critical policy-tampering signal. The engine returns decisions and records them locally. It does **not** run an attacker, modify an agent, or execute decoy content.

## Integration direction

The intended enterprise integration model is an embeddable decision component behind independently enforced boundaries:

- **Identity:** bind every event to an authenticated workload/agent identity and session.
- **Policy enforcement:** enforce capability grants outside the agent process.
- **Containment:** connect isolation decisions to OS-level controls (for example, namespaces, cgroups, seccomp, and network policy) with explicit escape testing.
- **Credential lifecycle:** connect revocation decisions to short-lived, independently managed credentials.
- **Telemetry:** export normalized events to existing SIEM/EDR/XDR systems.
- **Evidence:** preserve timestamps, policy versions, event provenance, and decision reasons.

The current interfaces are deliberately small so adapters can be added without coupling the core policy to a specific vendor.

## Security design principles

- The agent cannot modify its own trust policy through this project.
- Decoy names are metadata only; no executable bait or real secrets are created.
- Unknown event types fail closed.
- Deception is not treated as containment.
- Resource throttling must be bounded and must not become self-inflicted denial of service.
- Isolation and credential revocation must be enforced by independent trusted components.
- A decoy interaction alone is not proof of malicious intent; decisions must be evaluated against context and false-positive rates.

See [SECURITY.md](SECURITY.md) and [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md).

## Proof of Concept & Enterprise Customization Readiness

**Status: Early proof of concept — not production-ready.**

- **Demonstrated:** policy decisions, decoy routing decisions, session escalation state, SQLite event recording, and 11 passing unit tests in local development.
- **Not demonstrated:** real sandbox isolation, host protection, credential revocation, adversarial robustness, performance at enterprise scale, or vendor integration.
- **Next engineering gates:** externalize policy enforcement; implement a real isolated runtime; threat-test sandbox escape; add tamper-resistant remote audit; measure false positives, latency, and resource overhead; build one SIEM adapter.
- **Enterprise customization:** designed for modular adapters and private deployment, subject to integration work and independent security review.

### Changelog

- **0.1.0 — Initial PoC:** inert decoy catalog, capability policy, containment decisions, SQLite audit log, unit tests, and CI workflow.

## Intellectual Property & Authorship

Copyright © 2026 **ALY HUSSEIN ZOPAIR (علي حسين زبير ALY HUSSEIN ZOPAIR)**.

This project is published under the MIT License. The author attribution above identifies the original project authorship; the MIT License governs permitted use, modification, and redistribution. No endorsement, certification, or production-security guarantee is implied.

## Contributing

Issues and pull requests are welcome. Please include reproducible tests, clearly identify assumptions, and never submit real credentials, production secrets, malware, or data belonging to third parties.
