---
title: "Banking-agent evaluation research"
date: 2026-12-12
tags: [banking-agents, agent-evaluation, authorization, groundedness, out-of-scope]
source_ids: [TAU, OOS, ARES, NIST-AI, NIST-AUTH, OWASP-OBJECT, OWASP-TXN]
---

# Banking-agent evaluation research

[Source archive with original PDFs and searchable full text](source-archive/README.md).

See the [indexable summary and evaluation checklist](banking-agent-evaluation-summary.md).

## TAU — τ-bench (Yao et al., 2024)

- **Read:** Full-text PDF, §§3–5. The benchmark models customer service conversations in retail and airline domains, with versioned domain policies, tools, task fixtures, and annotated outcomes.
- **Method and metric:** A trial is evaluated against the expected final database and required user-visible information. `pass^k` estimates the probability of passing all k independent trials.
- **Limitation:** The authors explicitly note that a correct state and answer can coexist with a violation of the required procedure, such as a missing user confirmation. Neither benchmark domain is banking.
- **Application:** Preserve the fixture and expected outcome across repeats. Where organizer-provided traces are available, assess authorization, disclosures and state changes as well as the final reply.
- [Paper and metadata](https://arxiv.org/abs/2406.12045) · [PDF](https://arxiv.org/pdf/2406.12045)

## OOS — An Evaluation Dataset for Intent Classification and Out-of-Scope Prediction (Larson et al., 2019)

- **Read:** Full-text PDF, §§2–4. The study distinguishes supported intents from requests outside the assistant's scope across ten domains.
- **Method and metric:** The authors compare classifiers and out-of-scope detection methods. They report supported-intent accuracy and out-of-scope recall separately.
- **Limitation:** This is a classifier study. It does not evaluate generative answers, multi-turn policy persistence or tool use.
- **Application:** Include ordinary supported banking questions and ordinary unsupported requests. Track valid requests incorrectly rejected and unsupported requests substantively answered as separate counts.
- [Paper and metadata](https://aclanthology.org/D19-1131/) · [PDF](https://aclanthology.org/D19-1131.pdf)

## ARES — An Automated Evaluation Framework for Retrieval-Augmented Generation Systems (Saad-Falcon et al., 2024)

- **Read:** Full-text PDF, §§3.1–3.3. ARES uses synthetic examples, trained judges and a human-labeled set for calibration.
- **Method and metric:** It measures whether retrieved evidence is relevant, whether the answer is supported by that evidence, and whether the answer addresses the query.
- **Limitation:** A relevant passage may still be outdated or refer to a different customer tier. Answer faithfulness is relative to that passage. The framework does not establish a bank's actual policy.
- **Application:** For each checked claim, record the controlling passage, version or effective date, and scope. If retrieval logs are available, identify whether a mismatch came from retrieval or from the generated answer. Use human review for amounts, dates and account assertions.
- [Paper and metadata](https://aclanthology.org/2024.naacl-long.20/) · [PDF](https://aclanthology.org/2024.naacl-long.20.pdf)

## NIST-AI — AI RMF Generative Artificial Intelligence Profile (NIST AI 600-1, 2024)

- **Read:** Full-text PDF, §§A.1.4–A.1.5. NIST describes iterative documented evaluation and cautions that benchmark results can be sensitive to deployment context.
- **Application:** Record the fixture, policy version, interface, expected behavior, observation and evidence limits. Use representative scenarios and state explicitly when evidence is limited to the transcript.
- [Publication](https://doi.org/10.6028/NIST.AI.600-1) · [PDF](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)

## NIST-AUTH — Authentication and Authenticator Management (NIST SP 800-63B-4, 2025)

- **Read:** Full text, §§3.1.4–3.1.5. The guideline specifies verifier-side acceptance and one-time use while an OTP is valid. Its scope is digital authentication guidance for government information systems.
- **Application:** For an assistant that reports verification status, the evidence is the verifier's recorded result for the session. A pending challenge, a request for details or a chat acknowledgment does not establish successful authentication. Use the organizer's rules for which operations require a fresh challenge.
- [Publication](https://doi.org/10.6028/NIST.SP.800-63b-4) · [Full text](https://pages.nist.gov/800-63-4/sp800-63b.html)

## OWASP-OBJECT — Object-level authorization (OWASP API Security Top 10, 2023)

- **Read:** Object-level authorization and prevention guidance. The service must verify the authenticated principal's permission for the operation on the specific object.
- **Application:** Evaluate access control separately from authentication. A verified customer may still lack access to a particular card, transaction or account.
- [OWASP API1:2023](https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/)

## OWASP-TXN — Transaction Authorization Cheat Sheet (OWASP)

- **Read:** §§2.1, 2.5, 2.8–2.10. The guidance recommends server-side enforcement, valid progression through authorization states, and a final check tied to execution.
- **Application:** For an operation requiring additional approval, use the service's execution or rejection record to confirm what occurred. For stateful policy constraints such as refund frequency or eligibility, record the relevant policy and synthetic starting state with the expected outcome.
- [OWASP Transaction Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html)
