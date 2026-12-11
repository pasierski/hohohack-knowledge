"""Fetch only the explicitly reviewed CC BY papers; convert to page-marked Markdown.
Run locally with network access and pymupdf4llm installed. Review generated files before sharing.
"""
import json
from pathlib import Path
from urllib.request import Request, urlopen
import pymupdf
import pymupdf4llm

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / 'research/paper-manifest.json').read_text())
failures = []
for paper in manifest:
    if paper['license'] != 'https://creativecommons.org/licenses/by/4.0/':
        continue
    folder = ROOT / 'research/papers' / paper['slug']
    pdf = folder / 'original.pdf'
    url = 'https://arxiv.org/pdf/' + paper['id']
    try:
        if not pdf.exists():
            with urlopen(Request(url, headers={'User-Agent':'HoHoHackResearch/1.0'}), timeout=60) as response:
                data = response.read(50_000_001)
            if not data.startswith(b'%PDF-') or len(data) > 50_000_000:
                raise ValueError('Not a valid PDF or exceeds size limit')
            with pymupdf.open(stream=data, filetype='pdf') as doc:
                if doc.page_count == 0:
                    raise ValueError('Empty PDF')
            pdf.write_bytes(data)
        chunks = pymupdf4llm.to_markdown(str(pdf), page_chunks=True)
        header = ('# ' + paper['title'] + '\n\nAuthors: ' + paper['authors'] + '\nSource: ' + url + '\nLicense: ' + paper['license'] + '\nChanges: automated PDF-to-Markdown conversion; figures may be omitted and equations/tables may be incorrect. Consult original.pdf.\n')
        result = header + ''.join('\n\n## PDF page ' + str(i+1) + '\n\n' + chunk['text'] for i,chunk in enumerate(chunks))
        (folder / 'full-text.md').write_text(result, encoding='utf-8')
        print('OK', paper['slug'], len(chunks), 'pages')
    except Exception as exc:
        failures.append(paper['slug'])
        print('FAILED', paper['slug'], exc)
if failures:
    raise SystemExit('Incomplete: ' + ', '.join(failures))
