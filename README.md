# Ho Ho Hack — shared research workspace
Prepared 2026-12-11. General public research only; not a competition submission or prebuilt solution. Confirm the organizers permit prepared research before using it. The challenge briefs are not yet known.

## Start here
- [Knowledge index](KNOWLEDGE_INDEX.md) — source map.
- [Event](hackathon/event.md) and [rules verification](hackathon/regulations.md).
- [Team workflow](ideation/WORKFLOW.md) — choose, research, brainstorm, validate.
- [AI instructions](AGENTS.md) (also referenced by CLAUDE.md).

## Collaboration
Invite teammates through Settings → Collaborators. Keep competition implementation in a separate repository created during the event. Clone this private repository locally; pull before work, write independent files named with author/topic, commit and push frequently. Avoid concurrent edits to the same file. One person maintains the index and decision log. Never commit secrets, private data or restricted challenge materials; confirm rules before sending such material to external AI.

## Source status
The six paper directories contain original Markdown research notes and links to canonical versions. No PDF bytes or full-text conversions are bundled: network downloads failed in the preparation environment. `scripts/fetch_papers.py` can fetch the three explicitly verified CC BY 4.0 papers on a network-enabled machine and extract page-marked Markdown. The other papers stay link-only until rights are established. Extraction is not faithful typesetting; inspect tables, figures and equations in the original PDF. Some notes are abstract-based; each labels its depth. No source notes claim challenge requirements.

## Optional full-text preparation (Mac)
Run from this directory if permitted:
```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pymupdf pymupdf4llm
python scripts/fetch_papers.py
```
Review output and `git status` before committing. A download failure is reported rather than replaced with fake content.

```sh
git add research/
git commit -m "Add licensed academic PDFs and full-text Markdown"
git push
```
