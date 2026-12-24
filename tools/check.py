#!/usr/bin/env python3
"""Static checks of the manual repo. Exit code 1 on any problem."""
import glob
import json
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
errors = []
names = {p['name'] for p in yaml.safe_load(open('profiles.yaml'))['profiles']}
sys.path.insert(0, 'manutils')
import envcheck  # noqa: E402

for path in sorted(glob.glob('notebooks/*/*.ipynb')):
    nb = json.load(open(path))
    cells = nb['cells']
    tags = [t for c in cells[:2] for t in c.get('metadata', {}).get('tags', [])]
    if tags != ['manual-header', 'manual-envcheck']:
        errors.append(f'{path}: missing standard header/envcheck cells')
    else:
        key = re.search(r"check\('([^']+)'\)", ''.join(cells[1]['source']))
        if not key or key.group(1).split('+')[0] not in envcheck.PROBES and key.group(1).split('+')[0] != 'any':
            errors.append(f'{path}: unknown envcheck key')
    if not re.fullmatch(r'\d\d_[a-z0-9_]+\.ipynb', os.path.basename(path)):
        errors.append(f'{path}: file name must be NN_snake_case.ipynb')
    for i, c in enumerate(cells):
        s = ''.join(c['source'])
        if c['cell_type'] == 'code':
            for o in c.get('outputs', []):
                if o.get('output_type') == 'error':
                    errors.append(f'{path} cell {i}: saved error output')
            if re.search(r'(?<![\w/])\./(data|manutils)/', s):
                errors.append(f'{path} cell {i}: relative ./data or ./manutils path')
        for ref in re.findall(r'(?:\]\(|src=")(\.\./[^)"\s]+)', s):
            target = os.path.normpath(os.path.join(os.path.dirname(path), ref))
            if not os.path.exists(target):
                errors.append(f'{path} cell {i}: missing {ref}')
        for bad in ('jhas01', '10.129.', 'PostgreSQL environment', 'MongoDB environment', 'ClickHouse environment',
                    '**Data Science environment**', '**Spark environment**', 'DeepSeek V4 Pro', 'Kimi K2.6',
                    'GigaChat', 'GPT-OSS', 'Monday 00:00 UTC', 'Sign in with GSOM account', 'access_bucket',
                    'yandexcloud', 'GLM-5.3-Flash Free', 'flash-free'):
            if bad in s:
                errors.append(f'{path} cell {i}: stale text "{bad}"')

for path in glob.glob('README.md') + glob.glob('docs/*.md'):
    s = open(path).read()
    for ref in re.findall(r'\]\(((?!http|#)[^)\s]+)\)', s):
        target = os.path.normpath(os.path.join(os.path.dirname(path), ref.split('#')[0]))
        if not os.path.exists(target):
            errors.append(f'{path}: broken link {ref}')
    if 'jhas01' in s or '12 GB' in s or '12 ГБ' in s or 'DeepSeek V4 Pro' in s or 'Monday 00:00 UTC' in s \
            or 'Sign in with GSOM account' in s or 'yandexcloud' in s or 'Flash Free' in s or 'flash-free' in s:
        errors.append(f'{path}: stale text')

print('\n'.join(errors) if errors else 'all checks passed')
sys.exit(1 if errors else 0)
