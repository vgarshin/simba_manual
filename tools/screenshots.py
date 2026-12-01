#!/usr/bin/env python3
"""Takes manual screenshots of the SimBA hub and JupyterLab with Playwright (system Chrome).

  python3 tools/screenshots.py login            # once: opens a browser, you sign in by hand, session is saved
  python3 tools/screenshots.py list             # shots from tools/shots.yaml
  python3 tools/screenshots.py shoot [name ...] # all shots or the named ones -> images/shots/<name>.png

Secrets live OUTSIDE the repo, in ~/.config/simba-manual/ (see CONTRIBUTING.md):
  screenshots.env   SIMBA_URL, SIMBA_USER (hub username of the test account), SIMBA_TOKEN (hub API token of that account)
  state.json        browser session written by `login`
Nothing from there is printed or committed. Use a dedicated test account.
"""
import argparse
import json
import os
import stat
import sys
import time
import urllib.error
import urllib.request

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = os.path.expanduser('~/.config/simba-manual')
ENV_FILE, STATE_FILE = f'{CFG}/screenshots.env', f'{CFG}/state.json'


def load_env():
    env = dict(os.environ)
    if os.path.exists(ENV_FILE):
        if os.stat(ENV_FILE).st_mode & (stat.S_IRWXG | stat.S_IRWXO):
            sys.exit(f'{ENV_FILE} must be private: chmod 600 {ENV_FILE}')
        for line in open(ENV_FILE):
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                k, v = line.split('=', 1)
                env.setdefault(k.strip(), v.strip().strip('"\''))
    env.setdefault('SIMBA_URL', 'https://simba-gsom.pu.ru')
    return env


def api(env, method, path, body=None):
    req = urllib.request.Request(env['SIMBA_URL'].rstrip('/') + '/hub/api' + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={'Authorization': 'token ' + env['SIMBA_TOKEN'], 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        if e.code == 400 and method == 'POST':  # already running / pending
            return {}
        raise SystemExit(f'hub API {method} {path} failed: HTTP {e.code}')


def ensure_server(env, profile):
    """Starts the test user's server with the given profile slug and waits until it is ready."""
    user = env['SIMBA_USER']
    info = api(env, 'GET', f'/users/{user}')
    if not info.get('servers', {}).get('', {}).get('ready'):
        api(env, 'POST', f'/users/{user}/server', {'profile': profile} if profile else {})
        for _ in range(120):  # up to 20 minutes: a node may have to be added
            time.sleep(10)
            if api(env, 'GET', f'/users/{user}').get('servers', {}).get('', {}).get('ready'):
                break
        else:
            sys.exit('server did not become ready in 20 minutes')


def do_login(env):
    from playwright.sync_api import sync_playwright
    os.makedirs(CFG, mode=0o700, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome', headless=False)
        ctx = b.new_context()
        page = ctx.new_page()
        page.goto(env['SIMBA_URL'] + '/hub/login')
        input('Sign in with the TEST account in the opened window (MFA included), wait for the hub home page, then press Enter here... ')
        ctx.storage_state(path=STATE_FILE)
        os.chmod(STATE_FILE, 0o600)
        b.close()
    print('session saved to', STATE_FILE)


def shoot(env, names):
    from playwright.sync_api import sync_playwright
    cat = yaml.safe_load(open(f'{ROOT}/tools/shots.yaml'))
    shots, hide_hub = cat['shots'], cat.get('hide_on_hub_pages', [])
    todo = [s for s in shots if not names or s['name'] in names]
    if names and len(todo) != len(names):
        sys.exit('unknown shot name: ' + ', '.join(set(names) - {s['name'] for s in todo}))
    if any(s['kind'] != 'public' for s in todo):
        for k in ('SIMBA_USER', 'SIMBA_TOKEN'):
            if not env.get(k):
                sys.exit(f'{k} is not set, see {ENV_FILE}')
    if any(s['kind'] == 'hub' for s in todo) and not os.path.exists(STATE_FILE):
        sys.exit('no saved session: run `login` first')
    out = f'{ROOT}/images/shots'
    os.makedirs(out, exist_ok=True)
    base = env['SIMBA_URL'].rstrip('/')
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        for s in todo:
            vp = s.get('viewport', {'width': 1280, 'height': 800})
            if s['kind'] == 'lab':
                ensure_server(env, s.get('profile'))
                url = f"{base}/user/{env['SIMBA_USER']}/{s['path'].lstrip('/')}"
                # ?token= is rejected by this stack (302 to OAuth); the single-user server accepts the header
                ctx = b.new_context(viewport=vp, extra_http_headers={'Authorization': 'token ' + env['SIMBA_TOKEN']})
            elif s['kind'] == 'hub':
                url = base + s['path']
                ctx = b.new_context(viewport=vp, storage_state=STATE_FILE)
            else:
                url = base + s['path']
                ctx = b.new_context(viewport=vp)
            page = ctx.new_page()
            page.goto(url, wait_until='networkidle')
            for a in s.get('actions', []):
                if 'click' in a:
                    page.click(a['click'])
                elif 'wait' in a:
                    page.wait_for_selector(a['wait'])
                elif 'sleep' in a:
                    page.wait_for_timeout(int(a['sleep'] * 1000))
            if s.get('wait'):
                page.wait_for_selector(s['wait'])
            hide = (hide_hub if s['kind'] == 'hub' else []) + s.get('hide', [])
            if hide:  # keeps the layout, removes names and admin-only tabs
                page.add_style_tag(content=','.join(hide) + '{visibility:hidden !important}')
            if s.get('hide_display'):  # collapses the elements (e.g. file rows not meant for the manual)
                page.add_style_tag(content=','.join(s['hide_display']) + '{display:none !important}')
            masks = [page.locator(m) for m in s.get('mask', [])]
            target = f"{out}/{s['name']}.png"
            page.screenshot(path=target, mask=masks, mask_color='#888888')
            print('saved', os.path.relpath(target, ROOT))
            ctx.close()
        b.close()


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['login', 'list', 'shoot'])
    ap.add_argument('names', nargs='*')
    a = ap.parse_args()
    if a.cmd == 'list':
        for s in yaml.safe_load(open(f'{ROOT}/tools/shots.yaml'))['shots']:
            print(f"{s['name']:20} {s['kind']:6} {s['path']}  # {s.get('doc', '')}")
    elif a.cmd == 'login':
        do_login(load_env())
    else:
        shoot(load_env(), a.names)
