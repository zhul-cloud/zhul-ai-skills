"""Reproducible instruction-only Beta artifact; never publishes or installs."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install
from sales_beta import BOOTSTRAP

NAME = 'zhul-sales-assistant'
VERSION = 'v0.1.0-beta.1'

def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()

def build(root, output, commit, version=VERSION):
    root, output = Path(root).resolve(), Path(output).resolve()
    install.need(re.fullmatch(r'v\d+\.\d+\.\d+-beta\.[1-9]\d*', version), 'invalid Beta version')
    head = subprocess.check_output(['git', '-C', str(root), 'rev-parse', 'HEAD'], text=True).strip()
    install.need(head == commit and re.fullmatch(r'[0-9a-f]{40}', commit), 'source commit mismatch')
    install.need(not subprocess.check_output(['git', '-C', str(root), 'status', '--porcelain'], text=True), 'clean committed source required')
    install.need(not output.exists(), 'output already exists')
    name, original = install.codex_vnext_draft_entry(root)
    install.need(name == NAME, 'canonical name required')
    prefix = 'references/releases/' + version + '/'
    files = {prefix + k.removeprefix('references/'): v for k, v in original.items() if k != 'SKILL.md'}
    entry = original['SKILL.md'].decode().replace('references/', prefix)
    entry += ('\nInternal distribution version: ' + version + '. Lifecycle remains Draft. '
              'When sales-conversation mentions references/conversation-model.md, read the packaged '
              + prefix + 'sales-conversation-conversation-model.md. '
              'Use only this release’s packaged references; no unapproved enterprise evidence.\n')
    files['SKILL.md'] = entry.encode()
    output.mkdir(parents=True)
    package = output / (NAME + '-' + version + '.zip')
    with ZipFile(package, 'x', ZIP_DEFLATED) as z:
        for rel, raw in sorted(files.items()):
            info = ZipInfo(NAME + '/' + rel, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, raw)
    bootstrap = output / 'zhul-sales-assistant-bootstrap-v1.zip'
    bootstrap_files = {rel: (root / rel).read_bytes() for rel in BOOTSTRAP}
    with ZipFile(bootstrap, 'x', ZIP_DEFLATED) as z:
        for rel, raw in sorted(bootstrap_files.items()):
            info = ZipInfo(rel, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, raw)
    manifest = {'protocol': 'zhul-sales-beta-v1', 'skill': NAME, 'version': version,
                'channel': 'internal-beta', 'source_commit': commit,
                'minimum_codex': '0.167.0', 'minimum_updater': 1,
                'permissions': 'synthetic-only/no-external-actions/v1',
                'package': package.name, 'package_sha256': install.sha(package.read_bytes()),
                'files': install.hashes(files), 'bootstrap': bootstrap.name,
                'bootstrap_sha256': install.sha(bootstrap.read_bytes()),
                'bootstrap_files': install.hashes(bootstrap_files)}
    raw = canonical(manifest)
    (output / 'manifest.json').write_bytes(raw)
    (output / 'SHA256SUMS').write_text(install.sha(raw) + '  manifest.json\n' + manifest['package_sha256'] + '  ' + package.name + '\n' + manifest['bootstrap_sha256'] + '  ' + bootstrap.name + '\n')
    return {'source_commit': commit, 'manifest_sha256': install.sha(raw), **manifest}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source-root', type=Path, default=ROOT)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--expected-commit', required=True)
    a = p.parse_args()
    print(json.dumps(build(a.source_root, a.output, a.expected_commit), ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
