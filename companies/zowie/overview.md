# Zowie — partner intelligence
Checked 2026-12-11. Public documentation, not the challenge brief.

## Architecture
Zowie's customer-service platform combines a generative response system with configurable business workflows. Persona defines behavior and tone; knowledge retrieval supplies policy context; intent recognition routes requests. The Decision Engine executes structured business processes, while the Reasoning Engine handles knowledge-grounded responses. Channels cover messaging, email and voice; handoff routes unresolved cases to people; Supervisor supports diagnosis and monitoring.
Source: https://docs.zowie.ai/docs/introduction (native Markdown: append .md; index: https://docs.zowie.ai/llms.txt).

## Existing testing capabilities
AI Tester simulates conversations, repeats trials, checks configured criteria, identifies inconsistent outcomes and provides logs. The documentation labels it Early Access and says Decision Engine process testing is planned, rather than supported by the described current scope. This is a public-documentation observation, not confirmation of the company's internal roadmap.
Source: https://docs.zowie.ai/docs/ai-testing-module

## Questions for tomorrow
Which failure types matter most to the sponsor? Where does outcome verification happen? What is already in production versus planned? What is the authorized environment? Avoid assuming the documented gap is the challenge.
