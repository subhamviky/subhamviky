# Design documents

Every design document across my portfolio repositories. Each is Markdown on GitHub, with a PDF copy to view or download where one exists. All projects are independent reference implementations on synthetic data; each document states its own evidence boundary.

**Looking for how to use the frameworks?** Start with the [Enterprise-to-Agentic (E2A) Framework: Guides and API Reference](https://subhamviky.github.io/e2a-docs/): [Core](https://subhamviky.github.io/e2a-docs/core/) · [CQRS](https://subhamviky.github.io/e2a-docs/cqrs/) · [Adaptive agents](https://subhamviky.github.io/e2a-docs/orchestration/) · [Build](https://subhamviky.github.io/e2a-docs/build/) · [Providers](https://subhamviky.github.io/e2a-docs/providers/) · [PDF manuals](https://github.com/subhamviky/e2a-docs/tree/main/pdf). The documents below explain the design behind them.

| Repository | Documents |
|---|---|
| [E2A framework — governed agent runtime](#e2a-framework--governed-agent-runtime) | 6 |
| [E2A orchestration — adaptive read-only agent turns](#e2a-orchestration--adaptive-read-only-agent-turns) | 1 |
| [Managed providers — managed AI services behind E2A contracts](#managed-providers--managed-ai-services-behind-e2a-contracts) | 26 |
| [A2C, G2C and P0 — AI-assisted SDLC pipeline](#a2c-g2c-and-p0--ai-assisted-sdlc-pipeline) | 4 |
| [Financial settlement platform — ledger, outbox and saga](#financial-settlement-platform--ledger-outbox-and-saga) | 2 |
| [Payment reconciliation engine](#payment-reconciliation-engine) | 2 |
| [Order-to-cash agentic AI](#order-to-cash-agentic-ai) | 2 |
| [Enterprise finance GenAI assistant](#enterprise-finance-genai-assistant) | 4 |
| [Capability-oriented algorithms](#capability-oriented-algorithms) | 4 |

## E2A framework — governed agent runtime

Repository: [e2a-framework](https://github.com/subhamviky/e2a-framework)

| Document | Read | PDF |
|---|---|---|
| E2A framework: agentic core (HLD and LLD) | [Markdown](https://github.com/subhamviky/e2a-framework/blob/main/docs/design/core/E2A_FRAMEWORK_DESIGN.md) | [View](https://github.com/subhamviky/e2a-framework/blob/main/docs/design/core/E2A_Framework_Design_Document.pdf) · [Download](https://github.com/subhamviky/e2a-framework/raw/main/docs/design/core/E2A_Framework_Design_Document.pdf) |
| Deterministic CQRS profile | [Markdown](https://github.com/subhamviky/e2a-framework/blob/main/docs/design/cqrs/E2A_CQRS_DESIGN.md) | [View](https://github.com/subhamviky/e2a-framework/blob/main/docs/design/cqrs/E2A_CQRS_Design_Document.pdf) · [Download](https://github.com/subhamviky/e2a-framework/raw/main/docs/design/cqrs/E2A_CQRS_Design_Document.pdf) |
| AI-DLC profile (AI-assisted SDLC) | [Markdown](https://github.com/subhamviky/e2a-framework/blob/main/docs/design/aidlc/E2A_AIDLC_DESIGN.md) | [View](https://github.com/subhamviky/e2a-framework/blob/main/docs/design/aidlc/E2A_AIDLC_Design_Document.pdf) · [Download](https://github.com/subhamviky/e2a-framework/raw/main/docs/design/aidlc/E2A_AIDLC_Design_Document.pdf) |
| Framework family system design | [Markdown](https://github.com/subhamviky/e2a-framework/blob/main/docs/design/system/E2A_FAMILY_SYSTEM_DESIGN.md) | [View](https://github.com/subhamviky/e2a-framework/blob/main/docs/design/system/E2A_Family_System_Design_Document.pdf) · [Download](https://github.com/subhamviky/e2a-framework/raw/main/docs/design/system/E2A_Family_System_Design_Document.pdf) |
| **Reference:** Master abstraction reference | — | [View](https://github.com/subhamviky/e2a-framework/blob/main/docs/E2A_Master_Abstraction_Reference.pdf) · [Download](https://github.com/subhamviky/e2a-framework/raw/main/docs/E2A_Master_Abstraction_Reference.pdf) |
| **Records:** Engineering records (ADRs, security, operations) | [Folder](https://github.com/subhamviky/e2a-framework/tree/main/docs/engineering/) | [View](https://github.com/subhamviky/e2a-framework/blob/main/docs/engineering/E2A_Framework_Engineering_Records.pdf) · [Download](https://github.com/subhamviky/e2a-framework/raw/main/docs/engineering/E2A_Framework_Engineering_Records.pdf) |

## E2A orchestration — adaptive read-only agent turns

Repository: [e2a-orchestration](https://github.com/subhamviky/e2a-orchestration)

| Document | Read | PDF |
|---|---|---|
| E2A orchestration design | [Markdown](https://github.com/subhamviky/e2a-orchestration/blob/main/docs/design/E2A_ORCHESTRATION_DESIGN.md) | [View](https://github.com/subhamviky/e2a-orchestration/blob/main/docs/design/E2A_Orchestration_Design.pdf) · [Download](https://github.com/subhamviky/e2a-orchestration/raw/main/docs/design/E2A_Orchestration_Design.pdf) |

## Managed providers — managed AI services behind E2A contracts

Repository: [e2a-managed-providers](https://github.com/subhamviky/e2a-managed-providers)

| Document | Read | PDF |
|---|---|---|
| **Core and maps:** Managed providers core design | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/core/E2A_MANAGED_PROVIDERS_CORE_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/core/E2A_Managed_Providers_Core_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/core/E2A_Managed_Providers_Core_Design.pdf) |
| **Core and maps:** Models × clouds matrix | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/matrix/MODEL_CLOUD_MATRIX.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/matrix/Model_Cloud_Matrix.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/matrix/Model_Cloud_Matrix.pdf) |
| **Core and maps:** Agentic platforms × E2A family map | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/platforms/AGENTIC_PLATFORM_MAP.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/platforms/Agentic_Platform_Map.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/platforms/Agentic_Platform_Map.pdf) |
| **Anthropic:** Claude operated by Anthropic | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/anthropic/ANTHROPIC_OPERATED_CLAUDE_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/anthropic/Anthropic_Operated_Claude_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/anthropic/Anthropic_Operated_Claude_Design.pdf) |
| **Anthropic:** Claude on Amazon Bedrock | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/anthropic/CLAUDE_ON_AMAZON_BEDROCK_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/anthropic/Claude_on_Amazon_Bedrock_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/anthropic/Claude_on_Amazon_Bedrock_Design.pdf) |
| **Anthropic:** Claude in Microsoft Foundry | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/anthropic/CLAUDE_IN_MICROSOFT_FOUNDRY_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/anthropic/Claude_in_Microsoft_Foundry_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/anthropic/Claude_in_Microsoft_Foundry_Design.pdf) |
| **Anthropic:** Claude on Google Cloud | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/anthropic/CLAUDE_ON_GOOGLE_CLOUD_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/anthropic/Claude_on_Google_Cloud_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/anthropic/Claude_on_Google_Cloud_Design.pdf) |
| **OpenAI:** OpenAI API | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/openai/OPENAI_API_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/openai/OpenAI_API_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/openai/OpenAI_API_Design.pdf) |
| **OpenAI:** OpenAI in Microsoft Foundry | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/openai/OPENAI_IN_MICROSOFT_FOUNDRY_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/openai/OpenAI_in_Microsoft_Foundry_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/openai/OpenAI_in_Microsoft_Foundry_Design.pdf) |
| **OpenAI:** OpenAI on Amazon Bedrock | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/openai/OPENAI_ON_AMAZON_BEDROCK_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/openai/OpenAI_on_Amazon_Bedrock_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/openai/OpenAI_on_Amazon_Bedrock_Design.pdf) |
| **OpenAI:** OpenAI on Google Cloud | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/openai/OPENAI_ON_GOOGLE_CLOUD_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/openai/OpenAI_on_Google_Cloud_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/openai/OpenAI_on_Google_Cloud_Design.pdf) |
| **Google Gemini:** Gemini Developer API | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/gemini/GEMINI_API_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/gemini/Gemini_API_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/gemini/Gemini_API_Design.pdf) |
| **Google Gemini:** Gemini on Google Cloud | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/gemini/GEMINI_ON_GOOGLE_CLOUD_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/gemini/Gemini_on_Google_Cloud_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/gemini/Gemini_on_Google_Cloud_Design.pdf) |
| **Meta Llama:** Llama on cloud AI platforms | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/meta/LLAMA_ON_CLOUD_PLATFORMS_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/meta/Llama_on_Cloud_Platforms_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/meta/Llama_on_Cloud_Platforms_Design.pdf) |
| **Meta Llama:** OGX and self-hosted Llama | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/meta/OGX_SELF_HOSTED_LLAMA_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/meta/OGX_Self_Hosted_Llama_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/meta/OGX_Self_Hosted_Llama_Design.pdf) |
| **Grok (SpaceXSI):** Grok API | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/grok/GROK_API_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/grok/Grok_API_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/grok/Grok_API_Design.pdf) |
| **Grok (SpaceXSI):** Grok in Microsoft Foundry | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/grok/GROK_IN_MICROSOFT_FOUNDRY_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/grok/Grok_in_Microsoft_Foundry_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/grok/Grok_in_Microsoft_Foundry_Design.pdf) |
| **Grok (SpaceXSI):** Grok on Amazon Bedrock | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/grok/GROK_ON_AMAZON_BEDROCK_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/grok/Grok_on_Amazon_Bedrock_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/grok/Grok_on_Amazon_Bedrock_Design.pdf) |
| **Grok (SpaceXSI):** Grok on Google Cloud | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/grok/GROK_ON_GOOGLE_CLOUD_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/grok/Grok_on_Google_Cloud_Design.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/grok/Grok_on_Google_Cloud_Design.pdf) |
| **Concrete agents:** Concrete agents: business case to verification | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CONCRETE_AGENTS_DESIGN.md) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CONCRETE_AGENTS_DESIGN.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/design/CONCRETE_AGENTS_DESIGN.pdf) |
| **Concrete agents:** Concrete agent engineering | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CONCRETE_AGENT_ENGINEERING.md) | — |
| **Concrete agents:** Threat model | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CONCRETE_AGENT_THREAT_MODEL.md) | — |
| **Concrete agents:** Capability and verification ledger | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CONCRETE_AGENT_EVIDENCE_LEDGER.md) | — |
| **Concrete agents:** Cloud Run deployment | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/CLOUD_RUN_DEPLOYMENT.md) | — |
| **Concrete agents:** Live provider acceptance | [Markdown](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/design/LIVE_PROVIDER_ACCEPTANCE.md) | — |
| **Records:** Engineering records (ADRs, security, operations) | [Folder](https://github.com/subhamviky/e2a-managed-providers/tree/main/docs/engineering/) | [View](https://github.com/subhamviky/e2a-managed-providers/blob/main/docs/engineering/E2A_Managed_Providers_Engineering_Records.pdf) · [Download](https://github.com/subhamviky/e2a-managed-providers/raw/main/docs/engineering/E2A_Managed_Providers_Engineering_Records.pdf) |

## A2C, G2C and P0 — AI-assisted SDLC pipeline

Repository: [a2c-framework](https://github.com/subhamviky/a2c-framework)

| Document | Read | PDF |
|---|---|---|
| A2C architecture-to-code framework | [Markdown](https://github.com/subhamviky/a2c-framework/blob/main/docs/design/a2c/A2C_FRAMEWORK_DESIGN.md) | [View](https://github.com/subhamviky/a2c-framework/blob/main/docs/design/a2c/A2C_Framework_Design_Document.pdf) · [Download](https://github.com/subhamviky/a2c-framework/raw/main/docs/design/a2c/A2C_Framework_Design_Document.pdf) |
| G2C generate-to-class framework | [Markdown](https://github.com/subhamviky/a2c-framework/blob/main/docs/design/g2c/G2C_FRAMEWORK_DESIGN.md) | [View](https://github.com/subhamviky/a2c-framework/blob/main/docs/design/g2c/G2C_Framework_Design_Document.pdf) · [Download](https://github.com/subhamviky/a2c-framework/raw/main/docs/design/g2c/G2C_Framework_Design_Document.pdf) |
| P0 project bootstrap framework | [Markdown](https://github.com/subhamviky/a2c-framework/blob/main/docs/design/p0/P0_FRAMEWORK_DESIGN.md) | [View](https://github.com/subhamviky/a2c-framework/blob/main/docs/design/p0/P0_Framework_Design_Document.pdf) · [Download](https://github.com/subhamviky/a2c-framework/raw/main/docs/design/p0/P0_Framework_Design_Document.pdf) |
| **Records:** Engineering records (ADRs, security, operations) | [Folder](https://github.com/subhamviky/a2c-framework/tree/main/docs/engineering/) | [View](https://github.com/subhamviky/a2c-framework/blob/main/docs/engineering/A2C_Framework_Engineering_Records.pdf) · [Download](https://github.com/subhamviky/a2c-framework/raw/main/docs/engineering/A2C_Framework_Engineering_Records.pdf) |

## Financial settlement platform — ledger, outbox and saga

Repository: [financial-settlement-platform](https://github.com/subhamviky/financial-settlement-platform)

| Document | Read | PDF |
|---|---|---|
| Settlement platform design (HLD and LLD) | [Markdown](https://github.com/subhamviky/financial-settlement-platform/blob/main/docs/design/SETTLEMENT_PLATFORM_DESIGN.md) | [View](https://github.com/subhamviky/financial-settlement-platform/blob/main/docs/design/Settlement_Platform_Design_Document.pdf) · [Download](https://github.com/subhamviky/financial-settlement-platform/raw/main/docs/design/Settlement_Platform_Design_Document.pdf) |
| **Records:** Engineering records (ADRs, security, operations) | [Folder](https://github.com/subhamviky/financial-settlement-platform/tree/main/docs/engineering/) | [View](https://github.com/subhamviky/financial-settlement-platform/blob/main/docs/engineering/Settlement_Platform_Engineering_Records.pdf) · [Download](https://github.com/subhamviky/financial-settlement-platform/raw/main/docs/engineering/Settlement_Platform_Engineering_Records.pdf) |

## Payment reconciliation engine

Repository: [payment-reconciliation-engine](https://github.com/subhamviky/payment-reconciliation-engine)

| Document | Read | PDF |
|---|---|---|
| Reconciliation engine design (HLD and LLD) | [Markdown](https://github.com/subhamviky/payment-reconciliation-engine/blob/main/docs/design/RECONCILIATION_DESIGN.md) | [View](https://github.com/subhamviky/payment-reconciliation-engine/blob/main/docs/design/Reconciliation_Design_Document.pdf) · [Download](https://github.com/subhamviky/payment-reconciliation-engine/raw/main/docs/design/Reconciliation_Design_Document.pdf) |
| **Records:** Engineering records (ADRs, security, operations) | [Folder](https://github.com/subhamviky/payment-reconciliation-engine/tree/main/docs/engineering/) | [View](https://github.com/subhamviky/payment-reconciliation-engine/blob/main/docs/engineering/Payment_Reconciliation_Engine_Engineering_Records.pdf) · [Download](https://github.com/subhamviky/payment-reconciliation-engine/raw/main/docs/engineering/Payment_Reconciliation_Engine_Engineering_Records.pdf) |

## Order-to-cash agentic AI

Repository: [order-to-cash-agentic-ai](https://github.com/subhamviky/order-to-cash-agentic-ai)

| Document | Read | PDF |
|---|---|---|
| Order-to-cash design (HLD and LLD) | [Markdown](https://github.com/subhamviky/order-to-cash-agentic-ai/blob/main/docs/design/O2C_DESIGN.md) | [View](https://github.com/subhamviky/order-to-cash-agentic-ai/blob/main/docs/design/O2C_Design_Document.pdf) · [Download](https://github.com/subhamviky/order-to-cash-agentic-ai/raw/main/docs/design/O2C_Design_Document.pdf) |
| **Records:** Engineering records (ADRs, security, operations) | [Folder](https://github.com/subhamviky/order-to-cash-agentic-ai/tree/main/docs/engineering/) | [View](https://github.com/subhamviky/order-to-cash-agentic-ai/blob/main/docs/engineering/Order-to-Cash_Assistant_Engineering_Records.pdf) · [Download](https://github.com/subhamviky/order-to-cash-agentic-ai/raw/main/docs/engineering/Order-to-Cash_Assistant_Engineering_Records.pdf) |

## Enterprise finance GenAI assistant

Repository: [enterprise-finance-genai-assistant](https://github.com/subhamviky/enterprise-finance-genai-assistant)

| Document | Read | PDF |
|---|---|---|
| GenAI assistant design (HLD and LLD) | [Markdown](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/design/GENAI_ASSISTANT_DESIGN.md) | [View](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/design/GenAI_Assistant_Design_Document.pdf) · [Download](https://github.com/subhamviky/enterprise-finance-genai-assistant/raw/main/docs/design/GenAI_Assistant_Design_Document.pdf) |
| **Case studies:** Phase B: reliability and operations | [Markdown](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/case-studies/phase-b-reliability-and-operations.md) | [View](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/case-studies/phase-b-reliability-and-operations.pdf) · [Download](https://github.com/subhamviky/enterprise-finance-genai-assistant/raw/main/docs/case-studies/phase-b-reliability-and-operations.pdf) |
| **Case studies:** Phase C: customer-shaped delivery | [Markdown](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/case-studies/phase-c-customer-shaped.md) | [View](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/case-studies/phase-c-customer-shaped.pdf) · [Download](https://github.com/subhamviky/enterprise-finance-genai-assistant/raw/main/docs/case-studies/phase-c-customer-shaped.pdf) |
| **Records:** Engineering records (ADRs, security, operations) | [Folder](https://github.com/subhamviky/enterprise-finance-genai-assistant/tree/main/docs/engineering/) | [View](https://github.com/subhamviky/enterprise-finance-genai-assistant/blob/main/docs/engineering/Enterprise_Finance_GenAI_Assistant_Engineering_Records.pdf) · [Download](https://github.com/subhamviky/enterprise-finance-genai-assistant/raw/main/docs/engineering/Enterprise_Finance_GenAI_Assistant_Engineering_Records.pdf) |

## Capability-oriented algorithms

Repository: [capability-oriented-dsa](https://github.com/subhamviky/capability-oriented-dsa)

| Document | Read | PDF |
|---|---|---|
| Architecture: layers, lifecycle and results | [Markdown](https://github.com/subhamviky/capability-oriented-dsa/blob/main/docs/architecture.md) | — |
| Enterprise bridge: three worked problems | [Markdown](https://github.com/subhamviky/capability-oriented-dsa/blob/main/docs/enterprise-bridge.md) | — |
| Vocabulary: enterprise terms to computer science terms | [Markdown](https://github.com/subhamviky/capability-oriented-dsa/blob/main/docs/vocabulary.md) | — |
| **Records:** Architecture decision records | [Folder](https://github.com/subhamviky/capability-oriented-dsa/tree/main/docs/adr/) | — |

The showcase's [portfolio architecture and navigation guide](https://github.com/subhamviky/enterprise-agentic-showcase/blob/main/docs/PORTFOLIO_ARCHITECTURE_AND_NAVIGATION.md) gives role-based reading paths through the same documents.
