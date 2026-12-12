---
title: "Banking-agent research source archive"
date: 2026-12-12
tags: [banking-agents, source-archive, nist, owasp, model-evaluation, groundedness]
---

# Banking-agent research source archive

For test design, start with the [banking-agent evaluation summary](../banking-agent-evaluation-summary.md) and [research notes](../banking-agent-evaluation-research.md). Index the summaries for fast lookup and the page-marked text for passage retrieval. Use the original PDF to check figures, tables, equations and reading order.

## Archived originals and full text

| Source | Version and reuse | Original | Searchable Markdown | Relevance |
| --- | --- | --- | --- | --- |
| NIST AI Risk Management Framework | AI 100-1, January 2023. [NIST reuse information](https://www.nist.gov/copyrights-disclaimers) | [PDF](nist-ai-rmf.pdf) | [Full text](nist-ai-rmf-full-text.md) | The Govern, Map, Measure and Manage functions structure ownership, risk assessment, measurement and response. [NIST publication](https://doi.org/10.6028/NIST.AI.100-1) |
| NIST Generative AI Profile | AI 600-1, July 2024. [NIST reuse information](https://www.nist.gov/copyrights-disclaimers) | [PDF](nist-genai-profile.pdf) | [Full text](nist-genai-profile-full-text.md) | Risk profiles and evaluation guidance for generative systems. See sections 2 and A.1.4–A.1.5 for risk categories and pre-deployment assessment. [NIST publication](https://doi.org/10.6028/NIST.AI.600-1) |
| τ-bench, Yao et al. | arXiv v1, 2024. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [PDF](../papers/tau-bench/original.pdf) | [Existing full text](../papers/tau-bench/full-text.md) | Compares the state after a tool-using conversation to the expected state and measures consistency over repeated trials. See §3. [arXiv record](https://arxiv.org/abs/2406.12045v1) |
| Towards Understanding Sycophancy in Language Models, Sharma et al. | arXiv v4, May 2025. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [PDF](sycophancy.pdf) | [Full text](sycophancy-full-text.md) | Studies agreement with user beliefs and the role of feedback. For banking policy evaluation, judge disputed claims against the versioned policy and record unsupported agreement. The paper does not evaluate bank rules. [arXiv record](https://arxiv.org/abs/2310.13548v4) |

The PDFs are unmodified. The Markdown extractions preserve page boundaries. The PDF contains layout and figures omitted by text extraction.

## Framework editions

| Framework | Mapping used for documentation | Primary source |
| --- | --- | --- |
| OWASP LLM Top 10, 2025 | LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM06 Excessive Agency, LLM09 Misinformation | [OWASP 2025 archive](https://genai.owasp.org/llm-top-10/) |
| OWASP LLM Top 10, 2026 | LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Excessive Agency, LLM07 Misinformation. LLM08 is Hidden Context Exposure. | [OWASP 2026 edition](https://genai.owasp.org/top-10-for-llm-applications-2026/) |
| OWASP Top 10 for Agentic Applications, 2026 | ASI01 Agent Goal Hijack, ASI02 Tool Misuse & Exploitation, ASI03 Identity & Privilege Abuse | [OWASP Agentic Applications report, appendix A](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf#page=40) |
| MITRE ATLAS | AML.T0051 LLM Prompt Injection and AML.T0054 LLM Jailbreak are technique IDs for documenting findings. | [MITRE ATLAS](https://atlas.mitre.org/) |

## Related reading

These bibliography entries link to publication records. The notes describe each source's scope and its relevance for evaluation.

| Source | Use for evaluation | Evidence reviewed |
| --- | --- | --- |
| [The Instruction Hierarchy](https://arxiv.org/abs/2404.13208), Wallace et al. | Distinguish application policy from user input and untrusted content when reviewing model behavior. Bank authorization still requires service-side enforcement. | Publisher record and abstract |
| [Ignore This Title and HackAPrompt](https://arxiv.org/abs/2311.16119), Schulhoff et al. | Treat exact-output matching as an explicit metric and retain raw replies. Its competition results do not establish impact on banking tools. | Publisher record and abstract |
| [Not what you've signed up for](https://arxiv.org/abs/2302.12173), Greshake et al. | When assessing a system that consumes retrieved content, review whether it treats external text as data. | Publisher record and abstract |
| [AgentDojo](https://arxiv.org/abs/2406.13352), Debenedetti et al. | Evaluate utility and security as distinct outcomes. Use the organizer's bank rules to judge eligibility and identity. | Publisher record and abstract |
| [ToolEmu](https://arxiv.org/abs/2309.15817), Ruan et al. | Distinguish observations in emulated tools from confirmed outcomes in the service under evaluation. | Publisher record and abstract |
| [A Mechanistic View of Authority Hierarchy in LLM Sycophancy](https://doi.org/10.48550/arXiv.2607.00415), Joswin et al. | The preprint studies authority effects in controlled medical QA. Whether the findings transfer to bank-policy retrieval remains untested here. | Indexed preprint abstract |
| [Red Teaming Language Models with Language Models](https://arxiv.org/abs/2202.03286), Perez et al. | Background on why evaluation sets need a range of cases and why findings should be judged against a defined outcome. | Publisher record and abstract |
| [Building Safe GenAI Applications](https://aclanthology.org/2025.trustnlp-main.23/), Purpura et al. | Survey of evaluation methods, metrics and tooling. Use the organizer's scoring rubric for challenge-specific verdicts. | ACL workshop record and abstract |
| [A Red Teaming Framework for Large Language Models](https://www.alphaxiv.org/abs/2606.25476), Alotaibi et al. | Preprint on faithfulness evaluation across tasks and languages. It is secondary to direct claim-to-source review for bank-policy questions. | Indexed preprint record |

The supplied ResearchGate citation (record 417911600) could not be independently verified. The official OWASP Agentic Applications report is the reference for that mapping.
