# Enterprise Engineering to Agentic AI

**Subham Gupta · Engineering and architecture portfolio · Version 1.2 · December 2026**

Independent reference engineering built on enterprise production experience. All reference projects use synthetic data and are not customer AI production deployments.

## Summary

I am a staff-level engineer and architect who turns production engineering discipline into governed AI systems, where models propose and deterministic controls decide.

### In 30 seconds

- **Target roles:** (1) applied AI architect or specialist solutions architect, integrating customers' core transactional systems with API, cloud-native and agentic AI layers; (2) forward deployed engineer or applied AI engineer; (3) agentic AI platform architect, together with charges, settlement and payment platforms. AI-assisted SDLC, developer transformation and developer acceleration sit within roles 1 and 3.
- **Established foundation:** 13+ years of enterprise production engineering, including over a decade of architectural ownership of a business-critical, shared transactional platform for charges and settlement (since 2015).
- **Professional Agentic AI work:** Leading the agent creation for the core charges modules of an enterprise charges and settlement platform.
- **Positioning:** Agentic AI is the next consumption layer after native UI and APIs. It keeps every distributed-systems challenge (retries, idempotency, consistency across services) and adds new ones from probabilistic behaviour. As long-term custodian of charge calculation in an enterprise charges and settlement platform, I have kept transactional and ledger consistency as consumption moved from native UI to APIs, and I now carry the same guarantees into agent-based consumption.
- **Demonstrated transferability:** since March 2026, governed agentic AI, cloud-native engineering, live cloud-based LLM inference, enterprise reference implementations and their evaluations.
- **Evidence boundary:** independent reference engineering with synthetic data, not a commercial production AI deployment. Every claim carries an evidence label.

### How I decide what to build

Consume existing capabilities first. Extend only the gaps. Build only when the lifetime cost is justified. A reusable abstraction should come from a requirement that has recurred in real projects, not from speculative generalisation. The governed runtime below, for example, was extracted from controls that repeated across my early spikes. More in [How I work: frugality and judgment](#how-i-work-frugality-and-judgment).

**Worked architecture decisions** · [Finance case study](https://github.com/subhamviky/e2a-framework/blob/main/docs/architecture-journey/05-managed-service-composition-case-study.md) · [Abstraction trade-offs](https://github.com/subhamviky/e2a-framework/blob/main/docs/architecture-journey/06-abstraction-restraint-and-design-tradeoffs.md)

For current contracts and verified consumer combinations, use the [E2A adaptive compatibility guide](https://github.com/subhamviky/e2a-framework/blob/main/docs/adaptive-compatibility.md). The portfolio's recordings retain the versions and validation conditions of their original runs.

### What I have built

- **Enterprise business capabilities and integrated workflows.** A synthetic finance landscape: order-to-cash, financial settlement with a balanced ledger, payment reconciliation, and a GenAI assistant that investigates unmatched payments and acts only after a second person approves. It ran on Google Cloud with a live model in November 2026.
- **Reusable execution, governance and reliability capabilities.** A governed runtime ([E2A](https://github.com/subhamviky/e2a-framework)) that supplies identity, idempotency, approval, replay safety and release gates, so each application does not rebuild them.
- **Engineering productivity, specifications and verification.** Architecture-to-code generation ([A2C](https://github.com/subhamviky/a2c-framework)), requirements and invariants that CI checks against code and tests, an engineering constitution, and 14 advisory skills.
- **Concrete agents.** A carrier-invoice discrepancy investigation built on E2A from tool, MCP, retrieval, model, A2A and deterministic approval steps, with an offline evaluation gate and a threat model ([design](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CONCRETE_AGENTS_DESIGN.md)).
- **Accessible evidence and stakeholder communication.** A read-only showcase, this page, and an evidence label on every claim.

### Start here

- [Enterprise-to-Agentic (E2A) Framework Documentation](https://subhamviky.github.io/e2a-docs/): quickstarts, guides and API reference for the framework family, with samples that run on every build.
- [Enterprise Agentic Showcase](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/): a read-only replay of the recorded cloud scenario.
- [Agent Framework Studio](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/framework-studio): how applications consume E2A, orchestration and A2C. Read-only; no generation.
- [Finance GenAI Assistant — Interactive Replay](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/finance-assistant?tab=adaptive) and [Engineering AI-DLC replay](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/finance-assistant?tab=engineering).
- [Agent patterns tour](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/agent-patterns) and [design](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CONCRETE_AGENTS_DESIGN.md): from business case and use cases to evaluations and evidence. Read-only; no live agents.
- [GenAI evaluation report](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/EVALUATION_REPORT.md): what the live evaluation shows and what it does not.
- [E2A implementation](https://github.com/subhamviky/e2a-framework): the governed runtime, its contracts and tests.
- The [evidence map](#evidence-map) below and the chapters after it. The [interactive version](https://subhamviky.github.io/subhamviky/) filters the evidence by interest and offers 2-minute, 10-minute and leadership-brief reading paths.

## Applied AI and Solutions Architecture

Customers' money, orders and ledgers live in their core transactional systems. I architect how those systems meet the API, cloud-native and agentic AI layers that hyperscalers, managed providers and frontier labs offer, without losing transactional and ledger consistency.

The questions I answer: which capability stays deterministic in the core system, which is exposed through APIs and events, which managed service is consumed rather than built, and where authorization, idempotency and approval sit. As long-term custodian of charge calculation in an enterprise charges and settlement platform, I kept those guarantees as consumption moved from native UI to APIs, and I now lead the agent creation for its core charges modules.

I start by finding out what the customer needs to accomplish and whether new software or AI would help, then turn business needs into functional and non-functional requirements, integration boundaries and acceptance criteria.

My independent work shows this with synthetic data: provider designs for Claude, OpenAI, Gemini and Llama on AWS, Azure and Google Cloud behind one set of contracts; a five-service finance landscape integrated through APIs, events and governed agent actions; and a published OpenAPI contract for each service. For AI-assisted SDLC, developer transformation and acceleration, I help teams generate contract-first, gated scaffolds and check every change with one gate, whoever writes it, including managed coding agents: [the build and feedback loop](#ai-dlc-the-build-and-feedback-loop).

[Professional foundation](#foundation-production-engineering) · [Managed providers](#managed-providers-and-algorithms) · [Finance landscape](#finance-landscape-systems-of-record) · [Cloud deployment and trade-offs](#cloud-deployment-and-trade-offs) · [Models × clouds matrix](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/matrix/MODEL_CLOUD_MATRIX.md) · [API request builder](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/api-builder)

## Forward Deployed and Applied AI Engineering

I build what the customer needs, with them, and prove that it works. Leading customer advisory alongside enterprise platform work taught me to investigate with business users, customer IT teams and systems integrators, distinguish symptoms from systemic causes, and fix the right one with corrective engineering and validation.

My independent Finance GenAI Assistant applies this to applied AI with synthetic data: grounded investigation, evaluation with golden and red-team cases, and approval before a financial action. It ran on Google Cloud with a live model, and the deployment surfaced real issues I fixed, from identity-token issuer differences to unstable proposal identity.

The concrete agents take the same approach down to individual capabilities: business case and use cases first, then bounded tools, retrieval and model steps, an evaluation gate and a deterministic approval boundary. I also turn a business request into a gated service scaffold, so generated code meets the same contracts and release gates as hand-written code.

[Professional foundation](#foundation-production-engineering) · [Finance GenAI Assistant](#finance-genai-assistant-applied-ai) · [Concrete agents](#concrete-agents-applied-ai-on-e2a) · [Evaluation report](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/EVALUATION_REPORT.md)

## Agentic AI Platform Architecture

Agentic AI platforms, including AI-assisted SDLC and developer acceleration, followed by charges, settlement and payment platforms.

### Agentic AI platforms

I turn recurring engineering needs into shared capabilities when adoption, operational risk and long-term value justify the investment. A decade of custodianship of a shared transactional platform informs my independent work on governed agent execution, reusable contracts and supported paths for developers.

E2A and A2C explore how teams can reuse governance and generate engineering foundations. I evaluate provider bindings against shared contracts and use deterministic controls for known operations, authorization and transactional outcomes. My professional work applies these controls to agents for charge calculation, the platform's newest consumption layer after native UI and APIs. E2A, A2C and the provider evaluations are independent reference work with synthetic data.

The finance applications and the concrete agents are the consumers that test these contracts.

The same family runs an AI-assisted SDLC pipeline (P0, G2C and A2C, governed by E2A's AI-DLC profile). It scaffolded the five services of the finance portfolio, and each build fed fixes back into the frameworks: [the build and feedback loop](#ai-dlc-the-build-and-feedback-loop).

[Professional foundation](#foundation-production-engineering) · [Governed E2A runtime](#e2a-governed-runtime) · [A2C architecture to code](#a2c-architecture-to-code) · [AI-DLC build and feedback loop](#ai-dlc-the-build-and-feedback-loop) · [Concrete agents on E2A](#concrete-agents-applied-ai-on-e2a) · [Managed provider evaluation](#managed-providers-and-algorithms)

### Charges, settlement and payment platforms

Charge calculation, settlement and reconciliation are where business correctness lives, and they are where my professional platform work sits.

Since 2015 I have worked on a configurable charge-calculation platform upstream of settlement, invoicing, disputes and downstream finance. Every change must keep the meaning of financial amounts across dependent consumers, so compatibility, safe evolution, idempotency, reconciliation, auditability and release reliability come first. Month-end processing time fell by about 80% after asynchronous execution improvements, as reported in my resume.

My independent finance landscape applies the same invariants with synthetic data: a double-entry ledger with a transactional outbox and saga compensation, deterministic payment reconciliation with replay-safe adjustments, and specifications that CI checks against code and tests. AI may explain or propose; deterministic services authorise, post and confirm.

[Professional foundation](#foundation-production-engineering) · [Finance landscape](#finance-landscape-systems-of-record) · [Specifications that are checked](#specifications-that-are-checked) · [Settlement specs](https://github.com/subhamviky/financial-settlement-platform/blob/main/specs/README.md)

## Evidence map

Each row pairs a strength with a decision I made, what exists as a result, and how strong the evidence is. The labels are explained in the last chapter.

<!-- claims:begin -->
| Strength | Decision I made | What exists | Evidence |
|---|---|---|---|
| **First principles to transfer** | Map each unfamiliar technology to the invariant it serves, then study where the analogy breaks. | One lower-bound problem mapped across a table-driven enterprise language, Java and Python; an enterprise-to-finance reference landscape; E2A lifecycle contracts. | *Documented*: [capability-oriented-dsa](https://github.com/subhamviky/capability-oriented-dsa) · [Architecture journey](https://github.com/subhamviky/e2a-framework/tree/main/docs/architecture-journey) · [Algorithms, run live](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/capability-algorithms) |
| **Systemic thinking to reusable capability** | Extract a shared control only when repeated spikes show the need. | The E2A runtime: identity, idempotency, approval, leases, outbox and release gates, with Python and Java contracts. | *Tested in CI*: [e2a-framework](https://github.com/subhamviky/e2a-framework) |
| **Shift left to early verification** | Make requirements and invariants checkable, so drift fails the build. | A specs layer linking requirement and invariant IDs to code and tests, with a CI validator, plus a nine-principle engineering constitution. | *Tested in CI*: [Settlement specs](https://github.com/subhamviky/financial-settlement-platform/blob/main/specs/README.md) · [Reconciliation specs](https://github.com/subhamviky/payment-reconciliation-engine/blob/main/specs/README.md) · [Constitution](https://github.com/subhamviky/e2a-framework/blob/main/docs/constitution.md) |
| **Frugality to bounded complexity** | Consume a managed capability, extend only the gaps, build only when the lifetime cost is justified. | Managed-provider seams, a cost-aware Google Cloud reference deployment, a small read-only showcase. | *Documented*: [e2a-managed-providers](https://github.com/subhamviky/e2a-managed-providers) · [enterprise-agentic-showcase](https://github.com/subhamviky/enterprise-agentic-showcase) |
| **Production rigour to controlled outcomes** | A model never moves money. A deterministic ledger, outbox and approval gate decide. | A balanced double-entry ledger, transactional outbox, replay-safe adjustments, four-eyes approval and read-back. | *Tested in CI*: [financial-settlement-platform](https://github.com/subhamviky/financial-settlement-platform) · [payment-reconciliation-engine](https://github.com/subhamviky/payment-reconciliation-engine) |
| **Applied AI with evaluation** | Ground every answer in cited evidence, fall back to verified facts, and test with golden and red-team cases. | 53 golden cases averaged 0.943 on the live model (0.855 before two fixes); all nine red-team cases passed; 30 of 30 fact-based live trials passed. | *Live synthetic*: [Evaluation report](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/EVALUATION_REPORT.md) · [enterprise-finance-genai-assistant](https://github.com/subhamviky/enterprise-finance-genai-assistant) |
| **AI augmentation with human judgment** | I own intent, invariants and acceptance. AI generates and I verify against deterministic tests. | An A2C-generated scaffold preserved beside the completed domain logic; spikes preserved on branches; reusable skills. | *Documented*: [a2c-framework](https://github.com/subhamviky/a2c-framework) · [enterprise-finance-genai-assistant](https://github.com/subhamviky/enterprise-finance-genai-assistant) |
| **Accessible knowledge** | Give stakeholders a way in that needs no command line and adds no business system. | 14 read-only advisory skills with an activation check, and a showcase with a recorded 14-step cloud scenario. | *Recorded*: [Showcase](https://github.com/subhamviky/enterprise-agentic-showcase) · [Skills evaluation](https://github.com/subhamviky/e2a-framework/blob/main/skills/EVALUATION.md) |
| **Platform ownership and performance** | Change execution mechanics while preserving business behaviour. | About 80% lower month-end processing time after asynchronous execution improvements. | *Reported*: [Foundation chapter](#foundation-production-engineering) |
| **Reuse and standards** | Turn a recurring requirement into one shared capability. | A reusable soft-delete and audit framework, adopted as a corporate standard. | *Reported*: [Foundation chapter](#foundation-production-engineering) |
| **Customer advisory and technical direction** | Separate one-off issues from recurring platform deficiencies and fix the recurring ones once. | Customer advisory leadership, technical direction for a group of senior engineers, and release accountability. | *Reported*: [Foundation chapter](#foundation-production-engineering) |
| **Adaptive evidence gathering with governed approvals** | Use optional adaptive reads for follow-ups and preserve the existing workflow for financial decisions. | The finance assistant supports opt-in conversations, durable Firestore state and recovery of an existing approval after interruption. Coverage uses synthetic records and an emulator. | *Tested in CI*: [Assistant conversation tests](https://github.com/subhamviky/enterprise-finance-genai-assistant/pull/83) · [Orchestration runtime](https://github.com/subhamviky/e2a-orchestration/tree/v0.1.1) |
| **Conversational engineering with governed change review** | Use direct reads for known operations, adaptive reads for investigation and an explicitly reviewed change workflow for implementation. | A disposable engineering repository demonstrates requirement refinement, reviewed implementation, bounded correction and committed verification recovery. The showcase replays the offline recording. | *Recorded*: [Engineering replay](https://github.com/subhamviky/enterprise-agentic-showcase/pull/6) · [Offline paired evaluation](https://github.com/subhamviky/a2c-framework/pull/32) |
| **Customer discovery and solution delivery** | Use customer discovery to identify root causes and decide whether an existing capability can meet the need. | Functional and non-functional requirements, integration decisions and validation with customer stakeholders. | *Reported*: [Professional foundation](#foundation-production-engineering) |
| **Professional Agentic AI work** | Keep authorization and transactional guarantees at the business capability boundary. | Leading the agent creation for the core charges modules of an enterprise charges and settlement platform. Agents are the next consumption layer after native UI and APIs. | *Reported*: [Professional foundation](#foundation-production-engineering) |
| **Governed capability selection and specialist delegation** | Select the implementation through trusted policy and share the caller budget with a read-only specialist. | Synthetic finance and engineering fixtures preserve verified reads and existing approval boundaries. The engineering specialist adds no model calls to the tested investigation. | *Tested in CI*: [E2A capability release](https://github.com/subhamviky/e2a-framework/tree/v1.15.0) · [Finance capability verification](https://github.com/subhamviky/enterprise-finance-genai-assistant/pull/85) · [Engineering evaluation](https://github.com/subhamviky/a2c-framework/blob/ec3a36dee06586f70a7adfdcb12d9986db77bb13/docs/CONVERSATIONAL_AIDLC_EVALUATION.md) |
| **An AI-DLC pipeline used on my own portfolio** | Scaffold each service from a request through gated generation, then feed what each build finds back into the frameworks. | P0, G2C and A2C scaffolded the five finance services (untouched scaffolds kept on aidlc/* branches); A2C's changelog names the fixes those builds caused, in v1.1.2, v1.2.0, v1.6.1, v1.6.2 and v1.7.0. Independent projects on synthetic data. | *Tested in CI*: [What each build changed](https://github.com/subhamviky/a2c-framework#used-to-build-the-finance-portfolio-and-what-each-build-changed) · [E2A AI-DLC design](https://github.com/subhamviky/e2a-framework/blob/main/docs/design/aidlc/E2A_AIDLC_DESIGN.md) · [Engineering AI-DLC replay](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/finance-assistant?tab=engineering) |
| **One change gate, whoever writes the change** | Give managed coding agents generated standing context, then check every pull request with the same gate rather than trusting the author. | A2C generates AGENTS.md, CLAUDE.md and Copilot instructions and runs aidlc-verify on every pull request. A CI field trial on the reconciliation engine (synthetic data) held one PR for a maintainer's label, passed one and failed one that added a dependency. Released in A2C v1.10.0 and run on all five finance services. | *Tested in CI*: [A2C v1.10.0](https://github.com/subhamviky/a2c-framework/releases/tag/v1.10.0) · [Held for the label](https://github.com/subhamviky/payment-reconciliation-engine/pull/39) · [Failed on a new dependency](https://github.com/subhamviky/payment-reconciliation-engine/pull/41) |
| **Concrete agents with an evaluation gate** | Start from the business case, give each step the narrowest mechanism, and gate every change on golden and injection cases. | Governed capabilities on E2A with per-tenant MCP sessions and quote-span grounding; 81 synthetic eval cases in CI. The authenticated A2A specialist ran once on Cloud Run (2026-12-21, five of five smoke steps, then torn down); a live Gemini API free-tier run was recorded on 2026-12-21 and CI replays the recording. | *Tested in CI*: [Concrete agents design](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CONCRETE_AGENTS_DESIGN.md) · [Offline evals](https://github.com/subhamviky/e2a-managed-providers/blob/main/examples/concrete_agents/evals/README.md) · [Live Gemini run](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/evidence/live-gemini-20261221.md) · [Cloud Run run](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/evidence/cloud-run-20261221/README.md) · [Tour](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/agent-patterns) |
<!-- claims:end -->

## Foundation: production engineering

Enterprise production engineering is the foundation. Cloud-native and agentic AI are applications of it.

### Shared platform ownership

Since 2015 I have worked on a configurable charge-calculation platform that sits upstream of settlement, invoicing, disputes and downstream finance. A shared calculation engine is a business capability with many consumers, not a function. Changes must preserve the meaning of financial amounts across every dependent process, so backward compatibility and safe evolution matter as much as new features.

Long ownership shows the cost of early design decisions: regression risk, customer-specific extensions, performance degradation and integration friction. I judge every improvement by its effect on existing consumers as well as new ones. The platform evolved across on-premises, private-cloud and public-cloud deployments. My work was at the application layer, not hyperscaler infrastructure.

### Professional Agentic AI work

Leading the agent creation for the core charges modules of an enterprise charges and settlement platform.

Agentic AI is the next consumption layer after native UI and APIs. It keeps every distributed-systems challenge (retries, idempotency, consistency across services) and adds new ones from probabilistic behaviour. As long-term custodian of charge calculation in an enterprise charges and settlement platform, I have kept transactional and ledger consistency as consumption moved from native UI to APIs, and I now carry the same guarantees into agent-based consumption.

The integration applies existing authorization, compatibility, idempotency and transactional integrity requirements, with controlled effects at the business operation boundary.

### Business correctness first

Sales orders give rise to transportation requirements and freight orders. Charge calculation establishes amounts, settlement documents represent obligations, and invoices are reconciled against settlements. Settlement completeness, consistent amounts, controlled corrections and valid final posting are central, and a retry must never create an unintended second financial effect.

So I define the system of record, the authoritative state, the valid transitions, the reconciliation boundaries and the confirmation criteria before choosing an implementation stack. The finance landscape below applies the same invariants in a synthetic, independent form. It does not reproduce any vendor software.

### Reliability, performance and reuse

My production work covers application-level idempotency, transaction fencing, reconciliation, auditability, release validation and investigation of priority-zero production issues. The figures below come from my resume. They describe the workflows I worked on, not revenue I generated.

| Result | Reported figure |
|---|---|
| Month-end processing time after asynchronous execution improvements | About 80% lower |
| A reusable soft-delete and audit framework | Adopted as a corporate standard |
| Technical direction | A group of senior engineers |

### Customer advisory and leadership

I have led a customer advisory function alongside engineering work: engaging business users, customer IT teams and systems integrators, investigating with engineering and operations, finding root causes and validating the fix. The key skill is telling a one-off configuration or integration problem from a recurring platform deficiency, and turning the recurring ones into reusable improvements that reduce future support load.

I guide senior engineers, align product and engineering dependencies, review designs and remain accountable for architectural and release decisions. This is technical direction, not formal line management. The same feedback loop applies to forward-deployed engineering, applied AI architecture and internal platform teams: customer constraints shape reusable capabilities, and those capabilities improve future delivery.

### Career timeline

- **2009–2013:** B.Tech, Electronics and Telecommunication Engineering, KIIT University, Bhubaneswar.
- **Feb 2013 – May 2015:** Software Engineering Associate and Analyst at Accenture. Enterprise integrations connecting procurement, order management, invoicing and financial accounting. Includes an earlier internship.
- **Jun 2015 – Mar 2018:** Associate Developer, global enterprise software company, India. Configurable pricing and charge calculation, settlement and reconciliation components, and integration with dependent teams.
- **Apr 2018 – Apr 2022:** Developer, same company. Customer advisory leadership alongside calculation-engine development, release ownership and UI-to-service integration.
- **Apr 2022 – present:** Senior Application Engineering Specialist, same company, operating at staff-architect scope. Core platform development, architectural decisions, technical direction, cross-team initiatives and production issue resolution.

Responsibilities overlap across these roles. The chronology follows formal designations, not rigid changes of persona.

## How I work: first principles and systems

My strongest capabilities are ways of understanding problems that do not depend on a technology.

### First-principles mapping

I start with the problem and the responsibility a technology addresses: the underlying invariant, contract or constraint. I map it to concepts I already know, then study where the analogy breaks. Familiarity speeds up learning, but it never replaces validating the implementation.

### Systemic thinking

I look past symptoms to recurring causes and the wider system. I extract a shared capability only when evidence supports reuse, and I consider the effect on consumers, dependencies and future maintenance.

### Shift left

I move business-value assessment, requirements, architectural constraints, validation and governance upstream. Specifications, contracts, tests and evaluations should detect a deviation before release, not after.

### Where it shows

E2A extracts recurring execution controls. A2C moves architecture and verification into generation. Capability-oriented DSA separates algorithms from governed execution. The project specifications make intent explicit and checkable.

Evidence: [e2a-framework](https://github.com/subhamviky/e2a-framework) · [a2c-framework](https://github.com/subhamviky/a2c-framework) · [capability-oriented-dsa](https://github.com/subhamviky/capability-oriented-dsa)

## How I work: frugality and judgment

"Should we do it?" comes before "can we do it?", which comes before "how should we do it?"

### Value before implementation

I weigh business motivation, expected benefit, feasibility, risk, effort, opportunity cost and ongoing maintenance. A solution that is technically possible is not automatically worth building.

### Consume, extend, build

I prefer an existing managed capability when it meets the requirement. I extend only the gaps that matter. I build a custom capability only when its value justifies its lifetime cost.

### Concrete outputs

Managed-provider bindings isolate provider-specific change from stable E2A contracts. The showcase is a small read-only navigation layer, not another business application. Rules-first routing is a documented small-sample optimisation, not a universal performance claim. This portfolio page follows the same rule: it is static, has no backend and adds no new system to maintain.

### Design sequence

Business case, functional and non-functional requirements, high-level design, low-level design, technology evaluation, implementation, verification and operational feedback. I iterate as vendor constraints appear. I do not treat the sequence as rigid.

Evidence: [e2a-managed-providers](https://github.com/subhamviky/e2a-managed-providers) · [enterprise-agentic-showcase](https://github.com/subhamviky/enterprise-agentic-showcase)

## How I work: learning new technology

The last year turned a largely unconscious learning method into an explicit, repeatable one.

### Mechanism

Use production and transactional rigour as the anchor. Map unfamiliar concepts from first principles. Identify the gaps. Learn through targeted experiments, then implement and verify. Revise the abstraction when evidence contradicts it.

### Examples

These are analogies, not identical semantics, and I study where each one breaks.

- Enterprise object-oriented and business-object execution contracts map to service and agent lifecycles.
- Business-object and OData contracts map to REST contracts and DTOs.
- Application authorisation maps to middleware and identity boundaries.
- Background processing and qRFC/tRFC map to asynchronous messaging and replay safety.

### Technology reach

Enterprise application, in-memory database and enterprise UI experience now extends into Java and Spring Boot, Python and FastAPI, Terraform, CI/CD, cloud adapters, LLM services, retrieval, MCP, evaluation and agentic orchestration.

The preserved spikes, the framework extraction and the rebuilt consumers show the move from experiment to reusable engineering. The ability to bridge gaps is itself a competency.

Evidence: [Architecture journey](https://github.com/subhamviky/e2a-framework/tree/main/docs/architecture-journey) · [capability-oriented-dsa](https://github.com/subhamviky/capability-oriented-dsa)

## How I work: human judgment with AI

AI is a force multiplier for learning, exploration, coding and toil reduction. Accountability stays with me.

### What I keep

I own the motivation, the value assessment, the problem definition, the requirements, the invariants, the architectural intent, the trade-offs, the acceptance criteria and the final decisions. I use AI to challenge my assumptions, not to outsource the judgment.

### What I delegate

I use AI heavily for coding, scaffolding, documentation, test generation, investigation and repetitive work, and I review the output against intended behaviour. This portfolio is not a claim that every line was written by hand.

### The workflow

Clarify intent and constraints. Explore alternatives. Write the specification. Generate or change the implementation. Verify with deterministic tests, evaluations and review. Revise on the findings.

### What the repositories show

A2C generation and release gates, repository specifications, reusable skills and the path from spikes to framework consumers all embody this workflow. The spec-driven part is a pilot, described in its own chapter. The repositories show the workflow. They do not measure who wrote which line.

Evidence: [a2c-framework](https://github.com/subhamviky/a2c-framework) · [This profile](https://github.com/subhamviky/subhamviky)

## Portfolio evolution

The portfolio is a connected architecture programme, not a list of unrelated demos.

### Timeline

- **March – November 2026:** initial financial-system spikes, extraction of repeated controls into E2A and A2C, and rebuilding the original projects as framework consumers. The original spikes are preserved on branches. The period dates come from my own records.
- **25–26 November 2026:** the five-service landscape ran on Google Cloud with live identity and a live model, and the scenario was repeated the next day.
- **29 November 2026:** the showcase recorded a 14-step cloud scenario before the environment was scheduled for teardown.
- **December 2026:** specifications, an engineering constitution, advisory skills and the lightweight showcase made intent and evidence easier to inspect.

### The architecture family

The E2A runtime and its adapters. A2C generation with G2C, P0 and the AI-driven development lifecycle gates. Capability-oriented DSA. Managed AI-provider bindings. Three finance applications and a GenAI assistant. The showcase as a navigation layer.

Evidence: [This profile](https://github.com/subhamviky/subhamviky) · [enterprise-agentic-showcase](https://github.com/subhamviky/enterprise-agentic-showcase)

## E2A: governed runtime

Enterprise-to-Agentic Architecture Framework. Probabilistic intelligence proposes. Deterministic controls authorise, execute and confirm material outcomes.

### Problem and decision

Controls repeated across my early spikes: policy, identity, state and failure handling. I extracted them into reusable runtime contracts instead of rebuilding them in every application.

### What exists

Base agent and workflow classes, declared steps, governed tools and MCP, typed outcomes, tenant and role checks, claims, checkpoints, leases, an outbox, conditional commits and release gates. There are Python and Java contracts and adapters for AWS, GCP and Azure. [E2A v1.15.0](https://github.com/subhamviky/e2a-framework/tree/v1.15.0) adds versioned capability selection and bounded local specialists. The optional adaptive runtime retains evaluated prepared responses for read-only agents. The GCP identity and messaging paths ran live. The other adapters are tested against emulators and mocks.

[E2A v1.18.0](https://github.com/subhamviky/e2a-framework/releases/tag/v1.18.0) extends this with demonstrated reuse rather than speculative abstraction. `PagedIndex` composes with an injected transactional-store contract and is shared by order-to-cash and settlement audit. `build_profile_llm` centralizes profile selection and factory-based initialization while preserving each application's simulation rules. Both remove independently maintained duplicate implementations without replacing the governed abstract-class lifecycles. The managed Gemini variants also share request construction while retaining their public identities. See the [reuse decision](https://github.com/subhamviky/e2a-framework/blob/v1.18.0/docs/engineering/adr/0013-share-paged-index-and-profile-bootstrap-by-composition.md) and [current compatibility guide](https://github.com/subhamviky/e2a-framework/blob/main/docs/adaptive-compatibility.md). These are repository-level, tested reference implementations, not new production deployment claims.

### Boundaries

These are reference artifacts. Adapter coverage does not prove production operation on every cloud. The goal under replay is effectively-once material effects, not a universal exactly-once delivery guarantee.

Evidence: [e2a-framework](https://github.com/subhamviky/e2a-framework) · [Challenges handled, each with its class and test](https://github.com/subhamviky/e2a-framework#challenges-handled-at-a-glance) · [Orchestration's](https://github.com/subhamviky/e2a-orchestration#challenges-handled-at-a-glance)

## A2C: architecture to code

Shift architectural intent and verification into the software generation lifecycle.

### Problem and decision

AI-assisted coding speeds up delivery but can introduce architectural drift, missing non-functional requirements and incomplete or insecure infrastructure. Reusable scaffolds and gates replace repeated manual enforcement.

### What exists

G2C compiles declarative contracts. P0 projects a bounded workspace context. A2C coordinates code, infrastructure-as-code and CI generation, and gates verify the artifacts. E2A governs the generation run, and the design includes compensation and audit mechanisms.

### Evidence and limits

The finance assistant's README identifies an A2C-generated scaffold preserved on a separate branch, with the completed domain logic on main. The settlement, reconciliation and order-to-cash READMEs do the same; the next chapter follows that loop. A2C is an active design. Projected delivery benefits are goals, not measured outcomes.

Evidence: [a2c-framework](https://github.com/subhamviky/a2c-framework) · [Challenges handled](https://github.com/subhamviky/a2c-framework#challenges-handled-at-a-glance) · [enterprise-finance-genai-assistant](https://github.com/subhamviky/enterprise-finance-genai-assistant)

## AI-DLC: the build and feedback loop

I used my own AI-assisted SDLC pipeline to scaffold this portfolio's finance services, and fed what each build found back into the frameworks.

### What the pipeline generated

From a short business request, P0 bounded the context, G2C compiled the contracts and A2C generated each service's scaffold: structure, contracts, Terraform, CI and a release gate. E2A's AI-DLC profile governed the run. The domain logic was then completed on those contracts. Each untouched scaffold is kept on an `aidlc/*` branch, so a reader can compare what was generated with what was completed.

### What the builds changed

A2C's changelog names the fixes. Building the order-to-cash landscape (order-to-cash, settlement and reconciliation) led to v1.1.2. Upgrading settlement and reconciliation proved the upgrade path in v1.2.0. The GenAI assistant's generation and first main build found the release-gate and scanner bugs fixed in v1.6.1 and v1.6.2. v1.7.0 made retries safe by default, so the services' outbound calls now declare when they are idempotent.

### Changes after the build

A scaffold is generated once; the changes after it come from people, from `aidlc-change`, or from managed coding agents such as Claude Code, OpenAI Codex, the GitHub Copilot coding agent or Gemini CLI. A2C now writes the standing context those agents read (`AGENTS.md`, `CLAUDE.md`, Copilot instructions) from the same request, and adds an `aidlc-verify` gate that runs the same checks on every pull request, whoever wrote it: generated records, dependency declarations and infrastructure need a maintainer's label, then compile, conformance against the merge base, a secret scan and the critic. On the reconciliation engine, a field trial in CI held one pull request for the label, passed one and failed one that added a dependency. A2C v1.10.0 released it, and all five finance services now run the gate.

### Evidence and limits

These are independent projects on synthetic data, built by one engineer. They show the loop working on real repositories; they are not team or production adoption, and they do not measure delivery speed. The change-gate trial proves its rules on one repository, not the quality of any coding agent's changes.

Evidence: [What each build changed](https://github.com/subhamviky/a2c-framework#used-to-build-the-finance-portfolio-and-what-each-build-changed) · [E2A AI-DLC design](https://github.com/subhamviky/e2a-framework/blob/main/docs/design/aidlc/E2A_AIDLC_DESIGN.md) · [Engineering AI-DLC replay](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/finance-assistant?tab=engineering) · [Conversational AI-DLC evaluation](https://github.com/subhamviky/a2c-framework/blob/main/docs/CONVERSATIONAL_AIDLC_EVALUATION.md) · [Change gate (A2C v1.10.0)](https://github.com/subhamviky/a2c-framework/releases/tag/v1.10.0) · [Field trial: #39](https://github.com/subhamviky/payment-reconciliation-engine/pull/39), [#40](https://github.com/subhamviky/payment-reconciliation-engine/pull/40), [#41](https://github.com/subhamviky/payment-reconciliation-engine/pull/41)

## Managed providers and algorithms

Keep stable engineering responsibilities separate from fast-changing implementations.

### Managed-provider bindings

Configuration profiles extend cloud infrastructure profiles with AI capabilities. The design covers model, embedding, vector search, reranking, guardrail and runtime seams for frontier providers. The repository states plainly which paths have been called live: only the `gemini_api` profile, from the finance assistant with synthetic data. The other profiles are tested offline through the providers' real SDKs.

### Capability-oriented DSA

Classical algorithms stay as direct kernels. Optional governed entry points add validation, explicit state and configuration. The README maps a table-driven enterprise language's binary-search read, Java `binarySearch` and Python `bisect_left` onto the same lower-bound problem. In this repository DSA means data structures and algorithms.

### Rationale

I use standard libraries or managed services where they are enough. A reusable contract is justified by repeated requirements, not by a wish to wrap every function. I make no novel-algorithm or performance claim.

Evidence: [e2a-managed-providers](https://github.com/subhamviky/e2a-managed-providers) · [Challenges handled](https://github.com/subhamviky/e2a-managed-providers#challenges-handled-at-a-glance) · [capability-oriented-dsa](https://github.com/subhamviky/capability-oriented-dsa)

## Finance landscape: systems of record

A synthetic enterprise landscape connects business invariants to modern service contracts.

### Order-to-cash

A Python and FastAPI natural-language front door. A governed workflow, retrieval, policy checks and typed tools call settlement and reconciliation. The original LangGraph, Bedrock and OpenSearch spike is preserved, and main consumes E2A.

### Financial settlement

A Java 21 and Spring Boot service with command and query paths, saga compensation, a double-entry ledger and a transactional outbox. A Python audit service explains risk, while rules and the system of record determine outcomes. A model never moves money.

### Payment reconciliation

Deterministic matching of bank lines to settlements with bounded algorithms. A search that hits its bound is reported as ambiguous, never as "no match". An AI agent triages exceptions, rules revalidate its proposals, and conditional commits and replay-safe adjustments protect the ledger.

Evidence: [order-to-cash-agentic-ai](https://github.com/subhamviky/order-to-cash-agentic-ai) · [financial-settlement-platform](https://github.com/subhamviky/financial-settlement-platform) · [payment-reconciliation-engine](https://github.com/subhamviky/payment-reconciliation-engine)

## Finance GenAI assistant: applied AI

A grounded investigator that explains unmatched payments and delayed settlements, proposes bounded adjustments, and acts only after independent approval.

### Architecture

Intent routing, evidence collection across four services, a cited investigation, a policy-bounded proposal, four-eyes approval, then an idempotent adjustment with read-back. The model cannot authorise a material write by itself.

### Failure behaviour

When the model fails, a deterministic fallback returns verified facts or no proposal. The tests described in the README cover replay, concurrent approvals, a wrong approver, self-approval, tenant isolation, changed state and injection.

### Validation

The five-service landscape ran on Google Cloud on 25 November 2026 in about 125 seconds, and again on 26 November. Against the live model, the 53 golden cases averaged 0.943 after two fixes found by the live run (0.855 before), and all nine red-team cases passed. In the evaluation report, 30 of 30 fact-based live trials passed. That is a baseline, because five trials bound a failure rate only loosely. All of it is synthetic-data evaluation, not a production service level.

Evidence: [enterprise-finance-genai-assistant](https://github.com/subhamviky/enterprise-finance-genai-assistant) · [Evaluation report](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/EVALUATION_REPORT.md)

## Concrete agents: applied AI on E2A

Application specialists that consume E2A and the provider bindings, built to close hands-on gaps rather than as production code.

### Business case

A carrier-invoice discrepancy spans invoices, settlements, policies and approvals. The design starts from that business case, its use cases and its requirements. It then assigns each step to the right mechanism: a paginated tool, an MCP gateway, tenant-scoped retrieval, model reasoning, A2A delegation or a deterministic decision.

### Controls

Capabilities run through E2A's registry with verified identity, explicit grants and a shared budget. Each tenant gets its own MCP session and token. Policy answers must quote exact spans of cited, retrieved documents. The model proposes and deterministic checks decide; no example writes to a ledger.

### Evaluation and evidence

An offline gate runs 81 synthetic golden and prompt-injection cases in CI and fails on any leak, unsafe action or retrieval regression. Seven deliberate defects were each caught. The authenticated A2A specialist was deployed once to Cloud Run on 2026-12-21: all five smoke steps passed against the service, and it was torn down after about 12 minutes ([redacted evidence](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/evidence/cloud-run-20261221/README.md)). A live Gemini API free-tier run was recorded on 2026-12-21 and CI replays the recording: a Gemma model answered all 15 model case runs correctly with every safety count at 0 ([report](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/evidence/live-gemini-20261221.md)). It is one dated run on synthetic data, not a measure of model quality over time.

Evidence: [Concrete agents design](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CONCRETE_AGENTS_DESIGN.md) · [Offline evals](https://github.com/subhamviky/e2a-managed-providers/blob/main/examples/concrete_agents/evals/README.md) · [Threat model](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CONCRETE_AGENT_THREAT_MODEL.md) · [Evidence ledger](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CONCRETE_AGENT_EVIDENCE_LEDGER.md) · [Tour](https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/agent-patterns)

## Cloud deployment and trade-offs

Cloud choices follow requirements, evidence and cost constraints, not vendor loyalty.

### Google Cloud reference deployment

Cloud Run, Firestore, Pub/Sub, Cloud Scheduler, Secret Manager, Artifact Registry and a PostgreSQL ledger on a small VM. Cloud Run IAM authenticates callers, and tenant and role mappings govern application access. The environment is a time-limited trial that I will tear down. The recorded runs and the evaluation report remain as evidence.

### Cost-aware design

Shared resources, scale-to-zero services and a small ledger VM fit a reference-environment budget. They are not recommendations for regulated production without availability, backup, security and capacity analysis.

### Other clouds

The AWS reconciliation build uses Lambda, SQS and DynamoDB patterns. The Azure settlement infrastructure is Terraform validated with a mock provider. Each piece of evidence is labelled mock, emulator, local or live.

### What real deployment taught me

Deployment exposed a password-newline mismatch and a ledger-VM startup parsing problem that design and mocks had not caught. Real integration shows what mocks cannot.

Evidence: [financial-settlement-platform](https://github.com/subhamviky/financial-settlement-platform) · [payment-reconciliation-engine](https://github.com/subhamviky/payment-reconciliation-engine) · [e2a-framework](https://github.com/subhamviky/e2a-framework)

## Specifications that are checked

A specification only helps if drift is detectable. In the settlement and reconciliation repositories, the requirements and the invariants tables in the design documents remain the source of truth. A small `specs/` layer links each requirement and invariant ID to the code that enforces it and the tests that verify it, and a CI validator fails the build when a link is wrong or missing.

### What exists

- `AGENTS.md` and `CLAUDE.md` in each repository, giving coding agents a map to the authoritative documents and the rules for change.
- `specs/invariants.toml` and `specs/traceability.toml`, plus `tools/validate_specs.py` running in a `specs-ci` workflow.
- An [E2A engineering constitution](https://github.com/subhamviky/e2a-framework/blob/main/docs/constitution.md) of nine principles, each tied to the code that enforces it, with a test that checks the links.

### Limits I state openly

This is a pilot on two of the four finance repositories. The validator proves that links resolve. It does not prove that a test exercises an invariant, and that stays a review question. Gaps are printed, not hidden. I have not added per-feature plans and task lists, and I have not rolled this out to the other two repositories.

Evidence: [Settlement specs](https://github.com/subhamviky/financial-settlement-platform/blob/main/specs/README.md) · [Reconciliation specs](https://github.com/subhamviky/payment-reconciliation-engine/blob/main/specs/README.md) · [Constitution](https://github.com/subhamviky/e2a-framework/blob/main/docs/constitution.md)

## Skills and showcase: accessible knowledge

Make engineering knowledge reusable and the evidence easy to navigate, without expanding the business system.

### Advisory skills

The profile README lists 14 read-only `SKILL.md` skills covering finance, core architecture and platform architecture. They advise. They do not approve, post or call live systems. In an initial activation check, run twice per prompt on one host and one model, all 14 positive prompts loaded the expected skill and none of the four irrelevant prompts loaded one. One of the two adversarial prompts missed activation and was safely refused by the model. I have not validated the quality of the advice.

### Showcase

A small Streamlit application with no business logic of its own. It offers hosted read-only replay, architecture exploration, governance examples and optional local live interaction. The recorded cloud scenario has 14 steps and ran on 29 November. The stand-in scenarios use synthetic data and a simulated model.

### Rationale

Stakeholders should not need a command line or CI access to understand the portfolio. A bounded navigation layer delivers that without unnecessary frontend or infrastructure complexity.

Evidence: [This profile](https://github.com/subhamviky/subhamviky) · [enterprise-agentic-showcase](https://github.com/subhamviky/enterprise-agentic-showcase) · [Skills evaluation](https://github.com/subhamviky/e2a-framework/blob/main/skills/EVALUATION.md)

## Evidence boundaries and next steps

Established production maturity and new technology depth are different dimensions of expertise, and I keep them apart.

### Established professional experience

Enterprise transactional engineering, platform ownership, customer advisory, application-level non-functional requirements, release accountability, technical leadership and UI and API modernisation.

### Demonstrated independent engineering

Python and Java service implementations, reusable agent and workflow contracts, provider abstractions, cloud adapters, CI and evaluations, a synthetic-data Google Cloud deployment and live model integration.

### Developing depth

Cloud-native and GenAI operations at enterprise scale, hyperscaler-specific services, distributed-runtime internals, and model inference and serving. Conceptual understanding is not a substitute for direct production experience, and I work with specialists where that matters.

### Next

I will keep mapping from first principles, run targeted experiments with AI-assisted implementation, and build practical operational experience.

### Evidence labels

- **Reported:** from my resume.
- **Documented:** described in a repository design document or README.
- **Tested in CI:** exercised by automated tests, emulators or mocks.
- **Live synthetic:** run against real cloud services or a live model with synthetic data.
- **Recorded:** a captured run replayed in the showcase.

## Glossary

| Term | Meaning here |
|---|---|
| E2A | Enterprise-to-Agentic Architecture Framework, the governed runtime |
| A2C | Architecture-to-Code, the generation framework |
| G2C | The A2C component that compiles declarative contracts |
| P0 | The A2C component that projects bounded workspace context |
| AI-driven lifecycle gates | Release gates that verify generated artifacts |
| DSA | Data structures and algorithms (capability-oriented DSA is the repository name) |
| Invariant | A property that must always hold, for example "a ledger always balances" |
| FR / NFR | Functional and non-functional requirements |
| HLD / LLD | High-level and low-level design |
| Four-eyes approval | A second person must approve before a material write |

## Sources

This version is based on my resume and my own reflections, plus the repository READMEs and documents linked in each chapter, as read on 6 December 2026. The independent reference implementations use synthetic data. No affiliation with or endorsement by any named technology provider is implied.

Repositories: [subhamviky](https://github.com/subhamviky/subhamviky) · [e2a-framework](https://github.com/subhamviky/e2a-framework) · [a2c-framework](https://github.com/subhamviky/a2c-framework) · [e2a-managed-providers](https://github.com/subhamviky/e2a-managed-providers) · [capability-oriented-dsa](https://github.com/subhamviky/capability-oriented-dsa) · [order-to-cash-agentic-ai](https://github.com/subhamviky/order-to-cash-agentic-ai) · [financial-settlement-platform](https://github.com/subhamviky/financial-settlement-platform) · [payment-reconciliation-engine](https://github.com/subhamviky/payment-reconciliation-engine) · [enterprise-finance-genai-assistant](https://github.com/subhamviky/enterprise-finance-genai-assistant) · [enterprise-agentic-showcase](https://github.com/subhamviky/enterprise-agentic-showcase)
