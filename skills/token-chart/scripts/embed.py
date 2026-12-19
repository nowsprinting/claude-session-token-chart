#!/usr/bin/env python3
"""Write a copy of the token chart with a session or subagent embedded, and open it in the browser.

Usage: embed.py <session id | path to a session's or subagent's .jsonl>
"""
import glob, json, os, subprocess, sys, tempfile

if len(sys.argv) != 2:
    sys.exit(__doc__.strip())
arg = sys.argv[1]
if arg.endswith('.jsonl'):
    path = os.path.abspath(os.path.expanduser(arg))
else:
    root = os.environ.get('CLAUDE_CONFIG_DIR', os.path.expanduser('~/.claude'))
    hits = glob.glob(os.path.join(root, 'projects', '*', arg + '.jsonl'))
    if not hits:
        sys.exit(f'session not found: {arg}')
    path = hits[0]

if not os.path.isfile(path):
    sys.exit(f'not found: {path}')
stem = path[:-len('.jsonl')]
# A subagent's description sits beside it; a session's subagents sit in its folder.
# Recursive like a dropped folder: workflow subagents sit under subagents/workflows/<run>/.
files = [path, stem + '.meta.json'] + sorted(glob.glob(os.path.join(stem, 'subagents', '**', '*'), recursive=True))
embed = [{'name': os.path.basename(f), 'text': open(f, encoding='utf-8').read()}
         for f in files if f.endswith(('.jsonl', '.meta.json')) and os.path.isfile(f)]
page = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html'), encoding='utf-8').read()
# '<' is escaped so a "</script>" inside the session cannot close the tag.
data = json.dumps(embed).replace('<', '\\u003c')
page = page.replace('<script>', f'<script>const EMBED = {data};</script>\n<script>', 1)
out = os.path.join(tempfile.gettempdir(), f'token-chart-{os.path.basename(stem)}.html')
with open(out, 'w', encoding='utf-8') as f:
    f.write(page)
subprocess.run(['open', out], check=True)
print(out)
