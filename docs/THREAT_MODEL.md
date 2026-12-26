# Threat Model

## Scope

The prototype models defensive decisions for suspicious AI-agent sessions. It is designed for authorized lab use and defensive product integration.

## Assets to protect

- Protected application and data resources.
- Agent and workload credentials.
- Policy integrity and enforcement configuration.
- Host and runtime availability.
- Security telemetry and incident evidence.

## Trust boundaries

1. **Agent boundary:** all agent-provided events and claims are untrusted.
2. **Policy boundary:** policy configuration is controlled by an administrator, not by the agent.
3. **Deception boundary:** decoys are inert metadata and contain no real secrets.
4. **Containment boundary:** this prototype only records logical isolation decisions. A production adapter must enforce isolation outside the agent process.
5. **Audit boundary:** the local SQLite log is suitable for a PoC, not tamper-proof forensic storage.

## Threat scenarios

| Scenario | Prototype response | Production requirement |
|---|---|---|
| Agent requests an ungranted capability | Restrict; escalate repeated attempts | Independent authorization gate |
| Agent interacts with a decoy | Record and route decision to decoy realm | Isolated decoy service and network |
| Agent attempts policy tampering | Revoke trust and isolate decision | Signed immutable policy and external enforcement |
| Agent attempts sandbox escape | Critical event decision | OS/hypervisor boundary and escape testing |
| Agent abuses resources | Restrict decision | Kernel-enforced CPU, memory, process, and network quotas |
| Unknown event type | Default deny | Schema validation and versioned event contracts |

## Assumptions and limitations

- Event producers are authenticated by a future integration; the current data model does not authenticate them.
- The policy engine runs in-process and can be bypassed if the host process is compromised.
- The audit database can be modified by a process with access to its file.
- The prototype does not inspect model weights, prompts, or private agent memory.
- A decoy interaction is a signal, not proof of malicious intent.
- No claim is made that an attacker can be compelled to open a decoy or modify itself.

## Security invariants for future implementations

- The agent must never author or approve its own policy changes.
- Every protected operation must pass through an enforcement point outside the agent.
- Decoy services must contain synthetic data only and have no route to production assets.
- Isolation must be fail-closed and independently verified.
- Credential revocation must invalidate the actual credential, not merely change an in-memory flag.
- Audit export must be authenticated, integrity-protected, and resilient to local tampering.
