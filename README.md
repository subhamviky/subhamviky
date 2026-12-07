
# Hi, I'm Subham Gupta 👋

**Staff / Principal Platform & Agentic AI Engineering | Enterprise AI Architecture & Integration | Systems Architect & AI Architecture Framework Author**

*Translating 13+ years of enterprise production engineering, transactional integrity and distributed-systems discipline into governed cloud-native and Agentic AI architectures.*

*Independent reference engineering with synthetic data. Not a commercial production AI deployment.*

---

## 🚀 Explore My Work

Choose an entry point based on your interests and available time.

| Entry Point | What You Will Find | Suggested Time |
|---|---|---|
| **[Engineering Portfolio: interactive version](https://subhamviky.github.io/subhamviky/)** | The strengths, decisions and evidence behind this profile, filterable by interest, with an evidence label on every claim. Also as [Markdown](portfolio/ENGINEERING_PORTFOLIO.md) and [PDF](portfolio/Subham_Gupta_Engineering_Portfolio.pdf) | 2–10 minutes |
| **[Interactive Enterprise Agentic Showcase](https://github.com/subhamviky/enterprise-agentic-showcase)** | An accessible walkthrough of the integrated enterprise finance landscape, business workflows, architecture, AI governance and human approvals | 2–5 minutes |
| **[Architecture Journey: Enterprise → Cloud Native → Agentic AI](https://github.com/subhamviky/e2a-framework/tree/main/docs/architecture-journey)** | How enterprise production engineering responsibilities translate across runtime generations, why the frameworks emerged, and the evidence and limitations behind them | 5–15 minutes |
| **[Integrated Enterprise GenAI Reference Implementation](https://github.com/subhamviky/enterprise-finance-genai-assistant)** | Real Google Cloud deployment evidence, live LLM evaluations, financial workflows, governance controls and engineering validation | 10–20 minutes |
| **[E2A Framework — Technical Deep Dive](https://github.com/subhamviky/e2a-framework)** | Runtime architecture, execution contracts, governed tools, deterministic transaction boundaries, implementation patterns and tests | Detailed technical review |

**Short on time, or reading for a role?** Start with the [interactive Engineering Portfolio](https://subhamviky.github.io/subhamviky/): strengths, decisions and evidence, filterable by interest.

**Want to see the system run?** [Open the Enterprise Agentic Showcase](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/), a guided replay of the recorded cloud scenario.

The showcase provides guided architecture exploration, recorded cloud workflows, simulated governance scenarios and interactive demonstrations. It is a presentation and exploration layer, not an additional production business application.

### Find your way

Pick the line closest to your role. They overlap, and they all lead to the same evidence.

**Recruiters and hiring managers (2–5 minutes)**

- [Who I am: professional foundation](#professional-foundation)
- [What I proved: implementation and validation evidence](#-implementation-and-validation-evidence) and [what real deployment revealed](#what-real-deployment-revealed)
- [How I judge: why not simpler?](#why-not-simpler) and [claim and evidence discipline](#claim-and-evidence-discipline)
- [Evidence boundaries and areas I am still developing](https://subhamviky.github.io/subhamviky/#evidence-boundaries-and-next-steps)

**Executives and senior leaders: VP, director, CTO, product and programme leaders (5 minutes)**

- The business case: [solution overview](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/engineering/product/solution-overview.md) and [platform leverage and measured engineering outcomes](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/engineering/product/platform-leverage.md)
- Build-versus-buy judgment and cost: [frugality and judgment](https://subhamviky.github.io/subhamviky/#how-i-work-frugality-and-judgment), [why not simpler?](#why-not-simpler) and [cost-aware cloud choices](https://subhamviky.github.io/subhamviky/#cloud-deployment-and-trade-offs)
- Risk and control: models propose and deterministic controls decide, shown in [the validation evidence](#-implementation-and-validation-evidence)
- How far to trust the claims: [claim and evidence discipline](#claim-and-evidence-discipline). The [leadership brief reading path](https://subhamviky.github.io/subhamviky/#path-leadership-brief) on the portfolio page gathers these in about five minutes.

**Engineers and architects (10–20 minutes)**

- [Architecture journey](#architecture-journey--from-production-engineering-to-agentic-ai), [transferability](#production-engineering-transferability) and [the framework family](#-the-framework-family-at-a-glance)
- [E2A](#e2a--enterprise-to-agentic), [A2C](#a2c--architecture-to-code) and [deterministic CQRS and DSA](#deterministic-cqrs-and-capability-oriented-dsa)
- [From spikes to completed projects](#-from-architectural-spikes-to-completed-projects), [correct by design](#-architectural-philosophy--correct-by-design) and [NFR-first engineering](#nfr-first-engineering)

**Security, risk, compliance and finance-operations reviewers (10 minutes)**

- [Threat model](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/engineering/security/threat-model.md) and [data classification](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/engineering/security/data-classification.md)
- [SLOs and error budget](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/engineering/operations/slo-and-error-budget.md), [disaster recovery](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/engineering/operations/disaster-recovery.md) and [teardown and exit plan](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/engineering/operations/teardown-and-exit.md)
- Business invariants checked by CI: [settlement specs](https://github.com/subhamviky/financial-settlement-platform/blob/main/specs/README.md) and [reconciliation specs](https://github.com/subhamviky/payment-reconciliation-engine/blob/main/specs/README.md)
- Approval, replay and tenant-isolation controls shown as recorded attempts to break them: the Governance and reliability page of the [hosted showcase](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/)

**Reference**

- [Agent skills by audience](#-agent-skills-by-audience), [documentation index](#-architecture-and-engineering-documentation), [areas of focus](#areas-of-focus) and [connect](#connect)

---

## Professional Foundation

My work is grounded in **13+ years of enterprise product engineering, customer advisory, core platform development, architecture and technical leadership**, including over a decade (since 2015) of ownership of a financially critical shared charge-calculation platform at SAP.

My professional experience spans:

- Shared transactional platform architecture and reusable business capabilities.
- Financial correctness, transactional consistency, reliability and extensibility.
- Enterprise modernization and evolving application consumption contracts.
- Customer and partner advisory, complex production escalations and root-cause analysis.
- Cross-organizational architecture, integration and technical leadership.
- Long-term platform evolution, backward compatibility and production accountability.

The independent architecture R&D presented here explores how the engineering judgment developed through that professional experience translates into modern cloud-native and Agentic AI systems.

> **Production engineering experience is the foundation. Cloud-native and Agentic AI architectures are evolving applications of that foundation.**

---


## Core Thesis — The Evolution of Enterprise Consumption

Enterprise modernization and Agentic AI are connected engineering problems.

Throughout my professional journey, the consumption mechanisms of enterprise transactional capabilities have evolved from native enterprise user interfaces toward service-oriented APIs and increasingly distributed integration models.

I see Agentic AI as a further evolution of this consumption layer.

```text
        EVOLUTION OF ENTERPRISE CONSUMPTION

    Native Enterprise UI
    Human-driven business operations
                |
                v
    Service-Oriented APIs
    Programmatic business operations
                |
                v
    Agentic AI
    Probabilistic reasoning, retrieval,
    orchestration and governed tool execution


         CONTINUING ENGINEERING RESPONSIBILITIES

    Business correctness     Transactional integrity
    Reliability              Authorization
    Extensibility            Auditability
    Compatibility            Recovery
```

The consumption mechanisms change. The responsibility to preserve business correctness, transactional integrity and operational reliability remains.

Agentic AI introduces additional architectural requirements:

- Probabilistic reasoning and uncertain outputs.
- Context management and knowledge retrieval.
- Governed tool selection and execution.
- Explicit authorization and bounded autonomy.
- Evaluation of semantic quality and behavioral safety.
- Model-specific reliability, latency and cost considerations.
- Human oversight for material business decisions.

These requirements extend established enterprise engineering responsibilities rather than eliminating them.

Two principles guide my architectural work:

> **Same enterprise engineering invariants. Different runtime. New implementation mechanisms.**

> **Probabilistic intelligence may propose an action. Deterministic enterprise controls must authorize, execute and confirm material outcomes.**

---

## 🌐 Integrated Enterprise Finance Reference Landscape

The following independent reference applications explore how enterprise transactional systems can be augmented with governed Agentic AI while preserving deterministic business correctness.

They are inspired by publicly understood enterprise transportation, charge calculation, settlement, invoicing and reconciliation workflows.

All reference implementations use synthetic data and reproduce no employer system.

```text
                  ENTERPRISE FINANCE LANDSCAPE

    +-------------------+
    |   Order-to-Cash   |
    | Orders & workflow |
    +---------+---------+
              |
              v
    +-------------------+
    |    Financial      |
    |    Settlement     |
    | Ledger & audit    |
    +---------+---------+
              |
              v
    +-------------------+
    |     Payment       |
    |  Reconciliation   |
    | Matching & issues |
    +---------+---------+
              |
              v
    +-------------------------------+
    | Governed Enterprise GenAI     |
    | Assistant                     |
    |                               |
    | Investigate                   |
    | Explain                       |
    | Propose                       |
    +---------------+---------------+
                    |
                    v
          Human Authorization
                    |
                    v
          Deterministic Execution
                    |
                    v
          Confirmed Business Outcome


    Cross-cutting engineering capabilities:

    E2A  - Runtime, orchestration and governance
    A2C  - Architecture-to-code and delivery
    DSA  - Deterministic algorithmic operations
    CQRS - Transactional correctness
```

| Application | Business and Engineering Purpose | Repository |
|---|---|---|
| **Order-to-Cash Agentic AI** | Governed order workflows, multi-agent coordination and enterprise integration | [order-to-cash-agentic-ai](https://github.com/subhamviky/order-to-cash-agentic-ai) |
| **Financial Settlement Platform** | Financial settlement, double-entry ledger, auditability, saga compensation and transactional correctness | [financial-settlement-platform](https://github.com/subhamviky/financial-settlement-platform) |
| **Payment Reconciliation Engine** | Payment matching, discrepancy identification, idempotent processing and governed resolution | [payment-reconciliation-engine](https://github.com/subhamviky/payment-reconciliation-engine) |
| **Enterprise GenAI Assistant** | Grounded financial investigation, cited explanations, policy-controlled proposals and four-eyes approval | [enterprise-finance-genai-assistant](https://github.com/subhamviky/enterprise-finance-genai-assistant) |
| **Enterprise Agentic Showcase** | Interactive architecture exploration, recorded workflows and governance demonstrations | [enterprise-agentic-showcase](https://github.com/subhamviky/enterprise-agentic-showcase) |

---

## ☁️ Implementation and Validation Evidence

The integrated finance landscape has been deployed and exercised on **real Google Cloud infrastructure**, using synthetic workloads and live Gemini inference.

The reference deployment used Cloud Run, Firestore, Pub/Sub, a PostgreSQL ledger and Gemini within a free-tier-oriented architecture.

The assistant investigates why a payment is unmatched or a settlement is flagged, proposes a write-off within policy, and the deterministic ledger posts the authorized outcome only after approval by a second person.

### Selected Validation Evidence

| Engineering Dimension | Evidence |
|---|---|
| **Cloud integration** | End-to-end workflow across five deployed services |
| **Transactional correctness** | One authorized ledger posting; repeated execution produces no additional posting |
| **Human governance** | Requester cannot approve their own proposal; approval requires a second authorized person |
| **Tenant isolation** | Cross-tenant data access refused |
| **AI security** | Prompt-injection scenario refused |
| **Live-model evaluation** | 53 golden cases; mean score improved from 0.855 to 0.943 following fixes identified through live-model testing |
| **Adversarial evaluation** | All nine red-team cases passed in the reported evaluation run |
| **Operational debugging** | Real deployment and model-output failures identified, corrected and covered by regression tests |
| **Cost awareness** | Reference deployment operated within the reported free-tier budget |
| **Specification drift** | Requirement and invariant IDs linked to code and tests, with a CI validator that fails the build when a link is wrong (settlement and reconciliation; a pilot) |

### What Real Deployment Revealed

The first cloud deployment exposed issues that emulator-based tests had not identified, including:

- PostgreSQL credential formatting differences.
- Identity-token issuer inconsistencies.
- Model-generated JSON wrapped in Markdown fences.
- Reworded model explanations affecting proposal identity and potentially creating duplicate postable proposals.

These issues were investigated, corrected and covered by regression tests.

The objective was not merely to demonstrate successful execution, but to identify where architectural assumptions fail when exposed to real infrastructure and probabilistic model behavior.

### Supporting Evidence

- [Integrated GenAI reference implementation](https://github.com/subhamviky/enterprise-finance-genai-assistant)
- [Platform leverage and measured engineering outcomes](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/engineering/product/platform-leverage.md)
- [Interactive architecture and governance showcase](https://github.com/subhamviky/enterprise-agentic-showcase)

> **Evidence boundary:** These are independent reference implementations exercised on synthetic data, including real cloud integration and live-model validation. They demonstrate selected architectural capabilities and engineering practices, not commercial production-scale validation or production SLAs.

---

## Architecture Journey — From Production Engineering to Agentic AI

The framework family did not begin as a top-down attempt to invent abstractions for Agentic AI.

<details>
<summary><strong>Show the full journey: diagrams and the evolution of the independent work</strong></summary>

It emerged through architectural spikes designed to explore how established enterprise engineering responsibilities translate into cloud-native distributed systems and Agentic AI runtimes.

```text
    ENTERPRISE PRODUCTION ENGINEERING
    Professional experience and business invariants
                       |
                       v
    ARCHITECTURAL SPIKES
    Explore new runtimes and implementation mechanisms
                       |
                       v
    IDENTIFY RECURRING ENGINEERING RESPONSIBILITIES
    Contracts, execution, state, identity, policy,
    reliability, observability and recovery
                       |
                       v
    EXTRACT REUSABLE FRAMEWORK CAPABILITIES
    E2A, A2C, P0, G2C, AI-DLC, CQRS and DSA
                       |
                       v
    COMPLETE REFERENCE APPLICATIONS
    Rebuild the original applications as framework consumers
                       |
                       v
    INTEGRATED CLOUD AND LIVE-MODEL VALIDATION
    Test assumptions, identify failures and refine contracts
                       |
                       v
    INTERACTIVE ARCHITECTURE SHOWCASE
    Make the architecture accessible to technical
    and nontechnical stakeholders
```

### Evolution of the Independent Work

| Phase | Period | Purpose |
|---|---|---|
| **Architectural discovery** | March–April 2026 | Explore cloud-native and Agentic AI patterns through hands-on architectural spikes |
| **Framework extraction** | April–November 2026 | Identify recurring responsibilities and formalize reusable execution, governance and engineering contracts |
| **Reference application completion** | November 2026 | Rebuild the original applications using the framework family |
| **Integrated validation** | November 2026 | Exercise the applications together on real cloud infrastructure and against a live model |
| **Architecture accessibility** | December 2026 | Provide an interactive walkthrough of the architecture, workflows and evidence |

The framework family is therefore an outcome of architectural discovery and repeated implementation needs, rather than an assumption that every application requires a new framework.

The detailed reasoning, worked examples, evidence and limitations are documented in the [Architecture Journey](https://github.com/subhamviky/e2a-framework/tree/main/docs/architecture-journey).

</details>

---

## Production Engineering Transferability

The engineering responsibilities addressed by modern cloud-native systems are often recognizable from established enterprise environments.

<details>
<summary><strong>Show the cross-runtime responsibility table and caveats</strong></summary>

However, the implementation mechanisms, failure modes, operational boundaries and guarantees can differ substantially.

My approach is to:

1. Identify the underlying business invariant or engineering responsibility.
2. Understand how it was addressed in established enterprise environments.
3. Study how the responsibility changes across runtime and deployment models.
4. Evaluate the available cloud-native or Agentic AI mechanisms.
5. Implement and validate the correspondence through independent reference applications.
6. Explicitly identify where the correspondence stops.

### Representative Cross-Runtime Responsibilities

| Engineering Responsibility | Enterprise Runtime | Cloud-Native Runtime | Agentic AI Extension |
|---|---|---|---|
| Contract definition | Business-object and service contracts | API, event and service contracts | Agent and tool contracts |
| External consumption | Enterprise UI and service APIs | REST APIs, events and integration services | Agent-driven tool and service consumption |
| Business execution | Business operations and application logic | Domain services and command handlers | Governed tools and deterministic execution |
| Background processing | Scheduled and asynchronous application execution | Background jobs, queues and event-driven workers | Asynchronous agent and workflow execution |
| Parallel processing | Controlled work distribution and batching | Worker pools, replicas, concurrency and partitioning | Concurrent agent and tool execution |
| Transactional correctness | Transaction boundaries, locking and consistency controls | Local transactions, conditional writes, outbox and sagas | Deterministic authorization, execution and confirmation |
| Request context | Business and execution context | Request state and distributed tracing | Workflow state, agent context and memory |
| Authorization | Enterprise roles and application permissions | IAM, RBAC and service identities | Scoped agent identities and governed tool permissions |
| Validation | Business rules and application validations | Validators, policies and contract checks | Deterministic policies plus AI evaluations |
| Testing | Unit, integration and business-process tests | Contract, integration, resilience and property-based tests | Model evaluations, adversarial tests and behavioral verification |
| Recovery | Application retries, reconciliation and corrective processing | Retry, dead-letter handling, compensation and replay | Model fallback, workflow recovery and safe tool replay |
| Observability | Application logs and operational monitoring | Distributed logs, metrics and traces | Model, token, retrieval, evaluation and tool traces |
| System authority | Transactional system of record | Authoritative databases and domain services | Deterministic systems of record remain authoritative |

These are **conceptual correspondences of engineering responsibility**, not claims of identical technology, semantics or operational guarantees.

For example:

- Background execution and message distribution are related but distinct responsibilities.
- Batch size, worker concurrency and replica count are different scaling controls.
- Ordered message delivery does not by itself guarantee exactly-once business outcomes.
- AI evaluations extend conventional software testing; they do not replace it.
- A probabilistic model cannot be assumed to provide deterministic business correctness.

The detailed mappings, evidence classifications and limitations are available in:

**[Production Engineering Transferability — Enterprise → Cloud → Agentic AI](https://github.com/subhamviky/e2a-framework/blob/main/docs/architecture-journey/04-production-engineering-transferability.md)**

</details>

---

## 🧩 The Framework Family at a Glance

The framework family addresses recurring engineering responsibilities across the application lifecycle.

The objective is a reusable engineering foundation that translates business and architectural requirements into governed AI-enabled applications, with explicit execution contracts, deterministic transaction boundaries, cloud adapters and automated verification.

| Framework / Capability | Primary Responsibility | Repository |
|---|---|---|
| **E2A — Enterprise-to-Agentic** | Governed runtime, agent orchestration, execution contracts, identity, tools and deterministic transaction boundaries | [e2a-framework](https://github.com/subhamviky/e2a-framework) |
| **A2C — Architecture-to-Code** | NFR-aware generation of application code, tests, infrastructure and delivery artifacts | [a2c-framework](https://github.com/subhamviky/a2c-framework) |
| **P0 — Project Bootstrap** | Repeatable project, runtime and platform foundations | [a2c-framework](https://github.com/subhamviky/a2c-framework) |
| **G2C — Governed Contract Synthesis** | Translation of architectural intent into implementation-ready contracts | [a2c-framework](https://github.com/subhamviky/a2c-framework) |
| **Managed Provider Adapters** | Configuration-driven integration of model providers behind E2A contracts | [e2a-managed-providers](https://github.com/subhamviky/e2a-managed-providers) |
| **AI-DLC — Evaluation and Assurance Lifecycle** | Static checks, deterministic tests, AI evaluations and release gates | E2A and A2C |
| **Deterministic CQRS Profile** | Transactional command/query boundaries, idempotency, outbox, concurrency and compensation | E2A |
| **Capability-Oriented DSA** | Deterministic algorithmic operations with governed contracts and structured outcomes | [capability-oriented-dsa](https://github.com/subhamviky/capability-oriented-dsa) |

These are complementary lifecycle and control capabilities within one evolving architecture, not unrelated frameworks.

---

## Architectural Composition

```text
            BUSINESS / ARCHITECTURE INTENT
                         |
                         v
                        P0
             Context and Scaffolding
                         |
                         v
                        G2C
              Governed Contract Synthesis
                         |
               +---------+---------+
               |                   |
               v                   v
              A2C                 E2A
         Artifact Generation   Runtime Execution
               |                   |
               +---------+---------+
                         |
                         v
                       AI-DLC
              Evaluation and Assurance
```

Deterministic CQRS applies where transactional semantics require stronger correctness guarantees.

Managed provider adapters isolate supported provider-specific mechanisms.

Capability-oriented DSA provides deterministic algorithmic operations where business decisions require explicit, reproducible results.

Chronology and runtime composition are deliberately different views.

**E2A emerged first historically**, while P0 and G2C can execute earlier in a solution lifecycle because they prepare foundations and contracts before runtime execution.

---

## E2A — Enterprise-to-Agentic

🔗 [github.com/subhamviky/e2a-framework](https://github.com/subhamviky/e2a-framework)

E2A is the runtime and governance core of the framework family.

<details>
<summary><strong>Show E2A detail: capabilities, boundaries and multi-cloud portability</strong></summary>

It explores how established enterprise execution responsibilities can be extended into Agentic AI without transferring deterministic business authority to probabilistic models.

### Representative Capabilities

- Stable public lifecycle entry points.
- Protected extension hooks for bounded specialization.
- Explicit request-scoped execution context.
- Agent and workflow orchestration contracts.
- Governed RAG and knowledge boundaries.
- Governed REST and MCP tool execution.
- Identity, authorization and policy boundaries.
- Human approval for material business actions.
- Evaluation before trust.
- Reliability, observability and cost controls.
- Deterministic confirmation before material side effects are declared successful.

### Multi-Cloud Portability

E2A is designed around stable contracts and provider adapters.

Agent implementations written exclusively against supported common contracts can remain largely provider-independent.

Provider adapters, model capabilities, cloud infrastructure, identity mechanisms and operational guarantees remain intentionally isolated rather than assumed to be equivalent.

Reference mappings span AWS Bedrock, Google Cloud / Vertex AI, Microsoft Azure AI and standalone or open-model runtimes.

The repository documentation distinguishes implemented adapters, simulated provider integrations, architectural mappings and validated execution paths.

</details>

---

## A2C — Architecture-to-Code

🔗 [github.com/subhamviky/a2c-framework](https://github.com/subhamviky/a2c-framework)

A2C explores **Correct-by-Design generation**: translating architectural and non-functional requirements into governed engineering artifacts rather than relying exclusively on informal prompt instructions.

<details>
<summary><strong>Show A2C detail: generated artifacts, P0, G2C and AI-DLC</strong></summary>

Representative generated artifacts include:

- Application code.
- Tests and verification contracts.
- Runtime configuration.
- Infrastructure as Code.
- CI/CD definitions.
- Policy-aware templates.
- Evaluation and release gates.

The objective is to reduce repeated engineering effort while preserving explicit architectural ownership and verification.

### P0 — Project Bootstrap / Phase Zero

P0 separates project and platform foundation from later business-code generation.

Representative responsibilities include:

- Build and dependency metadata.
- Directory structure.
- Environment configuration.
- README and license scaffolding.
- Container artifacts.
- Developer automation.
- Runtime and platform selection.
- Baseline quality and security integration points.

### G2C — Governed Contract Synthesis

G2C translates architectural intent into implementation-ready contracts.

**Generate-to-Class** is the initial concrete realization, where E2A-governed generator agents produce framework and domain class structures.

The broader architectural direction includes:

- Class and interface contracts.
- Workflow contracts.
- Data contracts.
- API and event contracts.
- NFR contracts.
- Test and verification contracts.

### AI-DLC — Evaluation and Assurance Lifecycle

AI-DLC is a cross-cutting lifecycle spanning contract synthesis, generation, runtime execution and production feedback.

It covers:

- Static policy checks.
- Deterministic software tests.
- AI evaluations.
- Integration verification.
- Runtime reliability and cost evaluation.
- Release gates.
- Business-outcome feedback.

</details>

---

## Deterministic CQRS and Capability-Oriented DSA

Agentic workflows interacting with material business state require explicit boundaries between probabilistic reasoning and deterministic execution.

The Deterministic CQRS profile extends E2A where stronger transactional guarantees are required.

Representative responsibilities include:

- Command correctness and scalable reads.
- Idempotency and transaction fencing.
- Conditional state transitions.
- Transactional outbox behavior.
- Event contracts.
- Concurrency control.
- Saga compensation.
- Reconciliation and auditability.

[Capability-Oriented DSA](https://github.com/subhamviky/capability-oriented-dsa) applies similar engineering principles to deterministic algorithmic operations.

It explores governed entry points, declared operations, ordered configuration resolution, request identifiers and structured outcomes across classical data structures and algorithms.

Representative applications include exact matching, bounded subset search and deterministic reconciliation decisions.

---

## 🧩 Agent Skills by Audience

A small catalog of 14 advisory, read-only agent skills in the open `SKILL.md` format, grouped by who they serve. They carry the design rules from the frameworks in a form a coding assistant can load. They approve nothing, post nothing and call no live system.

| Audience | Skills | Where |
|---|---|---|
| **Finance domain** (business users, operations) | check ledger integrity, review an adjustment request, tell a duplicate from a revision, explain a payment variance | [Settlement skills](https://github.com/subhamviky/financial-settlement-platform/tree/main/skills), [Reconciliation skills](https://github.com/subhamviky/payment-reconciliation-engine/tree/main/skills) |
| **Core architecture** (developers) | governed agents, replay-safe execution, base-class contract, config-driven behaviour, ports and adapters, abstraction boundaries, architecture to implementation | [E2A skills](https://github.com/subhamviky/e2a-framework/tree/main/skills), [A2C skills](https://github.com/subhamviky/a2c-framework/tree/main/skills) |
| **Platform architecture** | enterprise-to-cloud mapping, non-functional-first sequence, release gate and evidence | [E2A skills](https://github.com/subhamviky/e2a-framework/tree/main/skills) |

**Evidence status:** the skills are proposed behaviour and their advice is unvalidated. A first activation check (two runs per prompt, one host and model) loaded the intended skill for all 14 positive prompts and none for the irrelevant ones. It missed one adversarial prompt, where the assistant refused safely without the skill. That check says nothing about answer quality.

---
## 📦 From Architectural Spikes to Completed Projects

The original architectural spikes remain available as historical branches.

The completed projects exercise the reusable framework contracts that emerged from those experiments.

| Project | Original Architectural Spike | Completed Reference Implementation |
|---|---|---|
| **Financial Settlement Platform** | Java services, Kafka, Redis, Spring AI and distributed transaction patterns | E2A Deterministic CQRS, double-entry ledger, saga, outbox and Python audit agent |
| **Payment Reconciliation Engine** | AWS serverless intake, DynamoDB, asynchronous processing and idempotency | Governed deterministic matching, E2A proposals, replay-safe write-offs and cloud adapters |
| **Order-to-Cash Agentic AI** | LangGraph, Bedrock and multi-agent workflow exploration | E2A agents, governed tools, human approvals, hybrid retrieval and release gates |

Each completed service was scaffolded through the AI-DLC pipeline using P0, G2C and A2C.

The completed applications also participate in an integrated end-to-end landscape demonstration.

<details>
<summary><strong>Show the five project stories (spike, rebuild and evidence for each)</strong></summary>

### Order-to-Cash Agentic AI Platform

🔗 [Completed project](https://github.com/subhamviky/order-to-cash-agentic-ai) · [Original spike](https://github.com/subhamviky/order-to-cash-agentic-ai/tree/spike/v1-original)

**Original spike — April 2026**

Python · FastAPI · LangGraph · Amazon Bedrock · OpenSearch · Terraform

Explored multi-agent coordination, hybrid retrieval, policy controls and idempotency.

**Completed reference implementation — November 2026**

Python · FastAPI · E2A · DSA · Cloud Run · Terraform

Five E2A agents participate in a governed workflow with typed tool outcomes, hybrid RAG, MCP, four-eyes human approval and an AI-DLC release gate.

The application participated in the integrated Google Cloud reference deployment with state persisted in Firestore.

### Cloud-Native Financial Settlement Platform

🔗 [Completed project](https://github.com/subhamviky/financial-settlement-platform) · [Original spike](https://github.com/subhamviky/financial-settlement-platform/tree/spike/v1-original)

**Original spike — April 2026**

Java 21 · Spring Boot · Spring AI · Kafka · Redis · PostgreSQL

Explored saga orchestration, compensation, distributed messaging, Redis-backed idempotency and financial-integrity controls.

**Completed reference implementation — November 2026**

Java 21 · E2A Deterministic CQRS · PostgreSQL · Python E2A Audit Agent · Terraform

Implements double-entry ledger behavior, saga compensation, transactional outbox, versioned event contracts, write-offs, refunds and policy-aware audit investigation.

Includes Azure-oriented infrastructure artifacts and participated in the integrated Google Cloud reference deployment.

### Cloud-Native Payment Reconciliation Engine

🔗 [Completed project](https://github.com/subhamviky/payment-reconciliation-engine) · [Original spike](https://github.com/subhamviky/payment-reconciliation-engine/tree/spike/v1-original)

Formerly `aws-reconciliation-engine`.

**Original spike — March 2026**

Python · FastAPI · AWS Lambda · SQS/DLQ · DynamoDB · Amazon Bedrock

Explored asynchronous processing, conditional-write idempotency, dead-letter handling and agent routing.

**Completed reference implementation — November 2026**

Python · E2A · DSA · DynamoDB / Firestore · Terraform

Implements governed matching operations, transactional state updates, deterministic decision boundaries and replay-safe write-offs integrated with the settlement ledger.

AWS-oriented infrastructure is exercised through a local AWS emulator in CI.

The Google Cloud configuration uses Cloud Run, Pub/Sub and Firestore and participated in the integrated reference deployment.

### Enterprise Finance GenAI Assistant

🔗 [enterprise-finance-genai-assistant](https://github.com/subhamviky/enterprise-finance-genai-assistant)

The assistant provides a governed Agentic AI consumption layer over the integrated finance reference applications.

Representative workflow:

1. Investigate a financial discrepancy.
2. Retrieve relevant business context.
3. Generate a grounded explanation.
4. Propose a resolution within policy.
5. Obtain authorization from an independent approver.
6. Execute through deterministic business services.
7. Confirm the resulting business outcome.
8. Preserve auditability and replay safety.

The application exercises the relationship between probabilistic reasoning and deterministic transactional correctness through real cloud integration, live-model evaluation and synthetic-data workflows.

### Enterprise Agentic Showcase

🔗 [Repository](https://github.com/subhamviky/enterprise-agentic-showcase) · [Interactive application](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/)

Developed in December 2026 as a lightweight presentation layer over the landscape above, this Streamlit application is designed to make the overall architecture accessible without requiring visitors to execute individual repositories, infrastructure deployments or command-line workflows.

It provides:

- Architecture diagrams and guided exploration.
- Integrated enterprise finance workflows.
- Recorded cloud execution evidence.
- Simulated AI governance and approval scenarios.
- Interactive reconciliation examples.
- Framework integration and documentation navigation.
- Automated UI tests.

The hosted showcase is read-only. Recorded workflows, simulated scenarios and simplified interactive examples are distinguished from actual cloud execution and live-model validation.

</details>

---

## 🏛️ Architectural Philosophy — Correct by Design

### Business Invariants Before Technology Selection

My architectural approach starts with the business problem and its required outcomes rather than a predetermined technology stack.

```text
    Business Problem and Use Case
                |
                v
    Functional Requirements
                |
                v
    Business Invariants and NFRs
                |
                v
    High-Level Architecture
                |
                v
    Low-Level Design and Contracts
                |
                v
    Technology and Runtime Selection
                |
                v
    Implementation and Verification
                |
                v
    Operational Feedback and Evolution
```

Technology selection remains iterative.

Provider capabilities, implementation constraints, operational requirements and validation results can influence architectural decisions without changing the underlying business invariants.

### Transactional Correctness as a Business Capability

Idempotency and reconciliation can be business features, not merely infrastructure safeguards.

For financial and settlement-oriented workflows, the appropriate control layer depends on the domain.

A useful calibration considers:

1. **Input mutability** — Can amounts or quantities legitimately change mid-flight?
2. **Output ambiguity** — Can identical values represent different business meaning?
3. **Audit exposure** — What are the consequences of an incorrect posting?
4. **Recovery requirements** — Can the business outcome be safely reconstructed or compensated?
5. **System authority** — Which component is authorized to confirm the final business state?

Higher ambiguity and exposure justify stronger business-layer controls, including explicit idempotency, reconciliation, transaction boundaries, sagas and ledger invariants.

Lower-risk workflows may be adequately protected by simpler controls.

> **Make invalid business states difficult or impossible by architecture before relying on exception handling.**

---

## NFR-First Engineering

A representative production-oriented implementation sequence used across the framework thinking is:

1. **Scaffold** — Establish structure and engineering standards.
2. **Infrastructure** — Establish a reproducible execution substrate.
3. **Observability** — Make system behavior measurable.
4. **CI/CD** — Automate engineering and verification gates.
5. **NFR controls** — Establish reliability, security, policy, cost and recovery boundaries.
6. **Business logic** — Implement domain capabilities on the governed foundation.

This is a reference implementation sequence, not a universal requirement that every application implement every layer.

Business requirements, architectural trade-offs and delivery constraints determine the appropriate level of engineering investment.

---

## Why Not Simpler?

A framework is useful only when the problem justifies it.

- If conventional deterministic application logic solves the problem, use it.
- If a bounded RAG assistant is sufficient, do not introduce transactional orchestration.
- If a single agent satisfies the requirements, do not introduce multi-agent coordination.
- If a managed cloud capability directly satisfies a requirement, prefer it over unnecessary custom abstraction.
- If existing enterprise service contracts provide sufficient controls, reuse them.
- Introduce E2A-level controls when probabilistic reasoning interacts with enterprise data, regulated boundaries, material business actions or systems of record.

The objective is not abstraction for its own sake.

A reusable platform is justified when multiple applications repeatedly require the same contracts, governance controls, observability and operational capabilities.

---

## 🎯 Vision — From Enterprise Engineering Patterns to Reusable Platform Capabilities

The long-term architectural direction is to translate recurring enterprise AI engineering friction into reusable platform capabilities.

| Recurring Engineering Need | Framework Response | Potential Productization Direction |
|---|---|---|
| Governed Agentic AI execution | E2A | Agent runtime and governance control plane |
| NFR-aware artifact generation | A2C | Developer productivity and paved-path tooling |
| Repeatable project foundations | P0 | Project bootstrap and platform tooling |
| Architecture-to-contract synthesis | G2C | Architect productivity tooling |
| Continuous evaluation and assurance | AI-DLC | AI quality and release-gating capabilities |
| Deterministic enterprise mutation paths | CQRS profile | Transactional integration patterns |
| Model and runtime portability | Managed provider adapters | Configuration-driven provider integration |
| Deterministic algorithmic operations | Capability-Oriented DSA | Reusable business algorithm capabilities |

The framework family is vendor-neutral by design.

Cloud-specific capabilities and operational guarantees are evaluated explicitly rather than hidden behind an assumption of universal portability.

These productization directions represent architectural possibilities, not claims of existing commercial products.

---

## Claim and Evidence Discipline

I distinguish professional production experience from independent architectural exploration, implementation and validation.

| Evidence Category | Meaning |
|---|---|
| **Professional production experience** | Enterprise engineering responsibilities handled in professional environments |
| **Production-derived engineering principle** | An architectural responsibility or invariant informed by professional experience |
| **Architectural correspondence** | A conceptual mapping between responsibilities across runtime models |
| **Framework invariant** | An architectural rule the framework intends to enforce |
| **Implemented capability** | A capability present in concrete code |
| **Architectural spike** | An experiment used to discover or challenge an architectural hypothesis |
| **Reference implementation** | An application exercising formalized architectural patterns |
| **CI / emulator validation** | Verification through automated tests, simulated providers or local infrastructure emulators |
| **Real cloud validation** | Selected workflows exercised against actual cloud infrastructure using synthetic data |
| **Live-model validation** | Selected behaviors evaluated against a real model rather than a simulated response |
| **Recommended production pattern** | Architectural guidance requiring contextual production validation |
| **Directional design** | An extension or hypothesis still under exploration |

Different repositories and execution paths have different levels of validation.

Some capabilities are exercised through CI, emulators and simulated models. Selected integrated finance workflows have also been exercised on real Google Cloud infrastructure with live Gemini inference.

Recorded cloud execution does not imply that every service remains continuously deployed or that every provider integration has been validated on real infrastructure.

No independent reference implementation is presented as commercial production-scale validation unless explicit supporting evidence establishes that claim.

---

## 📐 Architecture and Engineering Documentation

### Architecture Journey

- [Architecture Journey — Overview](https://github.com/subhamviky/e2a-framework/tree/main/docs/architecture-journey)
- [Engineering Invariants Across Runtimes](https://github.com/subhamviky/e2a-framework/blob/main/docs/architecture-journey/01-invariants-across-runtimes.md)
- [Deterministic to Probabilistic Architecture](https://github.com/subhamviky/e2a-framework/blob/main/docs/architecture-journey/02-deterministic-to-probabilistic.md)
- [Architecture Evolution and Framework Journey](https://github.com/subhamviky/e2a-framework/blob/main/docs/architecture-journey/03-journey.md)
- [Production Engineering Transferability](https://github.com/subhamviky/e2a-framework/blob/main/docs/architecture-journey/04-production-engineering-transferability.md)

### Framework Documentation

- [E2A Framework](https://github.com/subhamviky/e2a-framework)
- [A2C Framework](https://github.com/subhamviky/a2c-framework)
- [Managed Provider Adapters](https://github.com/subhamviky/e2a-managed-providers)
- [Capability-Oriented DSA](https://github.com/subhamviky/capability-oriented-dsa)
- [Cross-Runtime Mapping Tables](https://github.com/subhamviky/e2a-framework/blob/main/reference/mapping-tables.md)
- [E2A Framework Architecture Document — PDF](https://github.com/subhamviky/e2a-framework/blob/main/docs/Subham_Gupta_E2A_Enterprise_Agentic_Framework.pdf)
- [G2C Phase Trigger Decision Reference — PDF](https://github.com/subhamviky/a2c-framework/raw/main/docs/G2C_Phase_Trigger_Decision_Reference.pdf)

### Implementation and Validation

- [Enterprise Finance GenAI Assistant](https://github.com/subhamviky/enterprise-finance-genai-assistant)
- [Financial Settlement Platform](https://github.com/subhamviky/financial-settlement-platform)
- [Payment Reconciliation Engine](https://github.com/subhamviky/payment-reconciliation-engine)
- [Order-to-Cash Agentic AI](https://github.com/subhamviky/order-to-cash-agentic-ai)
- [Platform Leverage and Measured Engineering Outcomes](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/engineering/product/platform-leverage.md)
- [Enterprise Agentic Showcase](https://github.com/subhamviky/enterprise-agentic-showcase)
- [Engineering Portfolio](https://subhamviky.github.io/subhamviky/), with the evidence map
- Specification layers: [settlement](https://github.com/subhamviky/financial-settlement-platform/blob/main/specs/README.md), [reconciliation](https://github.com/subhamviky/payment-reconciliation-engine/blob/main/specs/README.md) and the [E2A engineering constitution](https://github.com/subhamviky/e2a-framework/blob/main/docs/constitution.md)

---

## Areas of Focus

- Enterprise and Agentic AI architecture.
- Agent runtimes, orchestration and governed execution.
- Enterprise AI integration and modernization.
- Distributed systems and transactional correctness.
- RAG and enterprise knowledge systems.
- MCP and governed tool integration.
- AI evaluation, observability and production readiness.
- Developer platforms and architecture-to-code engineering.
- Multi-cloud architecture and provider integration.
- Enterprise technical advisory and reusable solution architectures.

---

## Connect

[LinkedIn](https://www.linkedin.com/in/subham-gupta-0a05a058/) · [GitHub](https://github.com/subhamviky) · [Interactive Enterprise Agentic Showcase](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/)

---

## Design Principle

> **Same enterprise principles. Different runtime. Explicit boundaries. Measurable outcomes.**

---

### Independence, Confidentiality and Attribution

This portfolio represents independently led, AI-assisted architecture R&D informed by professional engineering experience and publicly available technical concepts.

The reference applications use synthetic data and independently developed implementations. They do not reproduce employer source code, internal configurations, confidential customer information or proprietary implementation details.

The framework family and reference applications are actively evolving. Architectural claims are bounded by the evidence documented in the relevant repositories.

All trademarks, service marks and logos referenced in architecture examples remain the property of their respective owners.

References to AWS, Google Cloud, Microsoft Azure, SAP, Meta, LangGraph and other technologies are for educational and architectural comparison and do not imply endorsement.
