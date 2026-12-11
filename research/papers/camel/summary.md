# Defeating Prompt Injections by Design

- Authors: Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, Florian Tramèr
- Year: 2025
- Source: https://arxiv.org/abs/2503.18813v2
- PDF: https://arxiv.org/pdf/2503.18813v2
- License: CC BY 4.0
- Reading depth: Abstract checked. Checked 2026-12-11.

## Method and findings (source-based)
CaMeL places controls outside the model: trusted instructions govern program flow, and capability-based checks govern data movement when tools are invoked. On AgentDojo, the authors report 77% task success with their stated security guarantees, versus 84% for the unprotected baseline. The guarantee depends on the paper’s threat model and implementation assumptions.

## Relevance and questions (team hypotheses)
Examine architectural separation and the security–utility trade-off. Verify threat model, assumptions, and limitations in the full paper before drawing conclusions.

## Next review
Read methods, experiment tables, limitations and appendix after the challenge is known. Add exact section/page references and distinguish the authors’ stated limitations from our hypotheses.
