#!/usr/bin/env python3
"""Prepare homepage/ without model calls: python scripts/build_homepage.py

Copies the aggregate files to homepage/data and writes homepage/docs from docs/ (Markdown and
HTML; needs the markdown package).
"""
import argparse
import json
from pathlib import Path
import re
import shutil
import sys

import markdown

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from cogjev.community import build_board
SITE = ROOT / 'homepage'
GITHUB = 'https://github.com/dengzhe-hou/CogJev'
# The leaderboard uses the latest files at their usual URLs. Documentation
# links into results/aggregate must still serve the original snapshot.
ARCHIVE_DOWNLOADS = {
    'table2.json': 'table2_arxiv_20261031.json',
    'table2.csv': 'table2_arxiv_20261031.csv',
    'results.json': 'results_aggregate.json',
    'api_time_cost_per_target.csv': 'api_time_cost_per_target_aggregate.csv',
}
PAGE = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · CogJev</title>
<link rel="icon" href="../assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@600&family=Noto+Sans:wght@400;600;700&display=swap">
<link rel="stylesheet" href="../style.css"></head><body>
<nav class="navbar" aria-label="Main navigation"><a href="../index.html#leaderboard">Leaderboard</a><a href="../index.html#tasks">Tasks</a><a href="../index.html#evaluate">Evaluate</a><a href="../index.html#resources">Resources</a></nav>
<main class="doc-page"><p class="doc-back"><a href="../index.html#resources">Back to CogJev</a></p>
{body}
</main></body></html>
'''


def site_link(match):
    """Point a link of a docs page at its place on the site, or at the repository."""
    link = match.group(1)
    if re.match(r'[a-z]+:|#', link):
        return match.group(0)
    path, _, anchor = link.partition('#')
    anchor = '#' + anchor if anchor else ''
    repo_path = Path('docs', path).as_posix().removeprefix('docs/../')
    if '/' not in path and path.endswith('.md'):
        target = path[:-3] + '.html'
    elif path.endswith('/'):
        target = f'{GITHUB}/tree/main/{repo_path}'
    elif path.startswith('../results/aggregate/'):
        name = Path(path).name
        target = '../data/' + ARCHIVE_DOWNLOADS.get(name, name)
    elif path == '../public_sources.json':
        target = '../data/public_sources.json'
    elif path == '../LICENSE':
        target = '../LICENSE.txt'
    else:
        target = f'{GITHUB}/blob/main/{repo_path}'
    return f'href="{target}{anchor}"'


def write_docs():
    out = SITE / 'docs'
    out.mkdir(exist_ok=True)
    for old in out.glob('*'):
        if old.is_file():
            old.unlink()
    for source in sorted((ROOT / 'docs').glob('*.md')):
        text = source.read_text()
        shutil.copy2(source, out / source.name)
        title = text.splitlines()[0].lstrip('# ').strip()
        body = markdown.markdown(text, extensions=['tables', 'fenced_code'])
        body = re.sub(r'href="([^"]+)"', site_link, body)
        (out / (source.stem + '.html')).write_text(PAGE.format(title=title, body=body))


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    shutil.copytree(ROOT / 'results/aggregate', SITE / 'data', dirs_exist_ok=True)
    for name in ['results.json', 'results.csv', 'table2.json', 'table2.csv', 'primary_sources.json', 'readout_sources.json']:
        shutil.copy2(ROOT / 'results/latest' / name, SITE / 'data' / name)
    for name in ['haiku_evaluation.json', 'haiku_uniform_intervals.json', 'haiku_timing.json', 'haiku_profiles.json', 'api_time_cost_per_target.csv', 'haiku_rlwm_curves.csv', 'figure4_rlwm_curves.csv']:
        shutil.copy2(ROOT / 'results/latest' / name, SITE / 'data' / name)
    for original, download in ARCHIVE_DOWNLOADS.items():
        shutil.copy2(ROOT / 'results/aggregate' / original, SITE / 'data' / download)
    catalog = json.loads((SITE / 'data/tasks.json').read_text())
    latest = json.loads((SITE / 'data/results.json').read_text())
    for task in catalog['tasks']:
        task['public_result_rows'] = sum(row['task'] == task['task_id'] for row in latest['rows'])
    (SITE / 'data/tasks.json').write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + '\n')
    shutil.copy2(ROOT / 'public_sources.json', SITE / 'data/public_sources.json')
    shutil.copy2(ROOT / 'LICENSE', SITE / 'LICENSE.txt')
    (SITE / 'data/community.json').write_text(
        json.dumps(build_board(ROOT), ensure_ascii=False, indent=2, allow_nan=False) + '\n')
    write_docs()
    print('Static homepage prepared at', SITE)


if __name__ == '__main__':
    main()
