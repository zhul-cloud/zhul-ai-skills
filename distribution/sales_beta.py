"""Local opt-in Beta updater. Trusts owner approval on fixed GitHub Releases only.

No model calls, remote scripts, privilege changes or customer data. The updater
itself is installed once from reviewed local source; downloaded ZIPs are data.
"""
import argparse
from contextlib import contextmanager
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import plistlib
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from zipfile import ZipFile, BadZipFile
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install as library

NAME = 'zhul-sales-assistant'
REPO = 'zhul-cloud/zhul-ai-skills'
REPO_ID = 1457723151
OWNER = 'zhul-cloud'
OWNER_ID = 131134476
LIMIT = 8_000_000
PERMISSIONS = 'synthetic-only/no-external-actions/v1'
BOOTSTRAP = ('install.py', 'distribution/sales_beta.py', 'distribution/manager.py',
             'hosts/universal.py', 'hosts/chatgpt/native_sales.py', 'applications/launch.py')
need = library.need
sha = library.sha


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def read_json(raw):
    need(len(raw) <= LIMIT, 'metadata too large')
    def unique(pairs):
        result = {}
        for k, v in pairs:
            need(k not in result, 'duplicate JSON key')
            result[k] = v
        return result
    return json.loads(raw, object_pairs_hook=unique)


def version(text):
    m = re.fullmatch(r'v(\d+)\.(\d+)\.(\d+)-beta\.([1-9]\d*)', text)
    need(m is not None, 'unsupported Beta version')
    return tuple(map(int, m.groups()))


def path_checked(path):
    # Check every existing ancestor, including Windows reparse points.
    path = Path(path).absolute()
    for parent in reversed((path, *path.parents)):
        library.manager.checked_path(parent)
    return path


def atomic_json(path, value):
    path = path_checked(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.new')
    need(not temp.exists(), 'unfinished metadata write; inspect before retry')
    with temp.open('xb') as f:
        f.write(canonical(value)); f.flush(); os.fsync(f.fileno())
    os.replace(temp, path)


class GitHub:
    """Use existing gh login; never takes tokens from case input or prints them."""
    def __init__(self, executable="gh"):
        self.executable = executable

    def get(self, endpoint, binary=False):
        need(endpoint == 'repos/' + REPO or endpoint.startswith('repos/' + REPO + '/'), 'untrusted endpoint')
        args = [self.executable, 'api', '--hostname', 'github.com', endpoint]
        if binary:
            args += ['-H', 'Accept: application/octet-stream']
        # gh uses HTTPS with certificate verification. No curl or shell fallback.
        result = subprocess.run(args, capture_output=True, timeout=60, check=False)
        need(result.returncode == 0, 'GitHub access denied/unavailable; old version retained')
        need(len(result.stdout) <= LIMIT, 'download too large')
        return result.stdout if binary else read_json(result.stdout)

    def approved_release(self):
        repo = self.get('repos/' + REPO)
        need(repo.get('id') == REPO_ID and repo.get('full_name') == REPO
             and (repo.get('owner') or {}).get('id') == OWNER_ID
             and type(repo.get('private')) is bool, 'untrusted repository identity')
        releases = self.get('repos/' + REPO + '/releases?per_page=100')
        candidates = []
        for r in releases:
            if r.get('draft') or r.get('prerelease') is not True:
                continue
            try:
                v = version(r['tag_name'])
            except (ValueError, TypeError):
                continue
            match = re.search(r'^ZHUL_BETA_APPROVAL_COMMENT_ID=([1-9]\d*)$', r.get('body') or '', re.M)
            if match:
                candidates.append((v, r, match.group(1)))
        need(candidates, 'no approved Beta Release candidate')
        # Do not silently fall back past an invalid latest approval.
        _, release, comment_id = max(candidates, key=lambda row: row[0])
        comment = self.get('repos/' + REPO + '/issues/comments/' + comment_id)
        author = comment.get('user') or {}
        need(author.get('login') == OWNER and author.get('id') == OWNER_ID,
             'approval is not by owner')
        match = re.search(r'^ZHUL_BETA_APPROVED_MANIFEST_SHA256=([a-f0-9]{64})$', comment.get('body') or '', re.M)
        need(match, 'owner approval missing/revoked')
        assets = release.get('assets', [])
        manifests = [a for a in assets if a.get('name') == 'manifest.json']
        need(len(manifests) == 1, 'missing/duplicate manifest asset')
        raw = self.asset(manifests[0])
        need(sha(raw) == match.group(1), 'owner manifest digest mismatch')
        manifest = read_json(raw)
        need(manifest.get('version') == release['tag_name'], 'release tag mismatch')
        packages = [a for a in assets if a.get('name') == manifest.get('package')]
        need(len(packages) == 1, 'missing/duplicate package asset')
        return raw, packages[0], {'release_id': release['id'], 'approval_comment_id': comment_id,
                                 'manifest_sha256': sha(raw), 'owner': OWNER}

    def asset(self, asset):
        need(type(asset.get('id')) is int and asset['id'] > 0 and
             type(asset.get('size')) is int and 0 < asset['size'] <= LIMIT, 'invalid asset')
        raw = self.get('repos/' + REPO + '/releases/assets/' + str(asset['id']), binary=True)
        need(len(raw) == asset['size'], 'truncated asset')
        return raw


def validate_package(manifest_raw, package_raw):
    m = read_json(manifest_raw)
    need(m.get('protocol') == 'zhul-sales-beta-v1' and m.get('skill') == NAME and
         m.get('channel') == 'internal-beta', 'untrusted package channel/name')
    version(m['version'])
    need(re.fullmatch(r'[a-f0-9]{40}', m.get('source_commit', '')), 'invalid source commit')
    need(m.get('minimum_updater') == 1 and m.get('minimum_codex') == '0.167.0' and
         m.get('permissions') == PERMISSIONS, 'incompatible updater/host/permissions')
    need(m.get('package') == NAME + '-' + m['version'] + '.zip', 'invalid package filename')
    need(len(package_raw) <= LIMIT and sha(package_raw) == m.get('package_sha256'), 'package digest mismatch')
    need(isinstance(m.get('files'), dict) and 1 < len(m['files']) <= 100, 'invalid files')
    files = {}
    total = 0
    with ZipFile(io.BytesIO(package_raw)) as z:
        need(len(z.infolist()) == len(m['files']), 'extra/duplicate ZIP entries')
        for item in z.infolist():
            rel = item.filename.removeprefix(NAME + '/')
            pure = PurePosixPath(rel)
            need(item.filename.startswith(NAME + '/') and rel not in files and
                 not pure.is_absolute() and '..' not in pure.parts and '\\' not in rel and ':' not in rel and
                 str(pure) == rel and not item.is_dir(), 'unsafe ZIP path')
            mode = item.external_attr >> 16
            need(mode & 0o170000 in (0, 0o100000) and item.file_size <= 1_000_000,
                 'linked or oversized ZIP item')
            prefix = 'references/releases/' + m['version'] + '/'
            need(rel == 'SKILL.md' or (rel.startswith(prefix) and pure.suffix == '.md'),
                 'executable or unversioned payload rejected')
            total += item.file_size
            need(total <= LIMIT, 'expanded package too large')
            raw = z.read(item)
            need(sha(raw) == m['files'].get(rel), 'file digest mismatch')
            files[rel] = raw
    need(set(files) == set(m['files']), 'missing files')
    entry = files.get('SKILL.md', b'').decode('utf-8')
    need(entry.startswith('---\nname: ' + NAME + '\n') and '\n---\n' in entry,
         'invalid canonical Skill entry')
    return m, files


class Updater:
    def __init__(self, home=None, state=None):
        self.home = path_checked(Path.home() if home is None else home)
        self.state = path_checked(state or self.home / '.zhul-sales-assistant-updater')
        self.dest = path_checked(self.home / '.agents/skills' / NAME)
        self.config = self.state / 'config.json'
        self.journal = self.state / 'transaction.json'

    @contextmanager
    def locked(self):
        self.state.mkdir(parents=True, exist_ok=True)
        lock = path_checked(self.state / 'lock')
        with lock.open('a+b') as handle:
            if os.name == 'nt':
                import msvcrt
                if lock.stat().st_size == 0:
                    handle.write(b'0'); handle.flush()
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            try:
                self.recover()
                yield
            finally:
                if os.name == 'nt':
                    handle.seek(0); msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)

    def settings(self):
        return read_json(self.config.read_bytes()) if self.config.exists() else {}

    def recover(self):
        if not self.journal.exists():
            return
        j = read_json(self.journal.read_bytes())
        need(re.fullmatch(r'\d{8}T\d{12}Z', j['backup']), 'invalid journal backup')
        backup = path_checked(self.state / 'backups' / j['backup'])
        need(backup.parent == self.state / 'backups', 'invalid recovery journal')
        if not self.dest.exists() and backup.exists():
            os.rename(backup, self.dest)
        if not j.get('existing', True) and not self.dest.exists():
            self.journal.unlink(); return
        need(self.dest.exists(), 'manual recovery needed; no verified current entry')
        library.installed(self.dest) if j.get('managed') else library.manager.tree(self.dest)
        self.journal.unlink()

    def inspect(self):
        files = library.installed(self.dest)
        receipt = library.manager.read_json(self.dest / library.RECEIPT)
        beta = receipt.get('beta')
        if beta:
            need(sha(canonical(beta['manifest'])) == beta['manifest_sha256'], 'changed Beta receipt')
            need(all(files.get(k) == v for k, v in beta['manifest']['files'].items()), 'changed Beta payload')
        return receipt

    def publish(self, files, manifest=None, migrate=False):
        """Stage, verify, then publish by rename; journal restores interrupted gap.

        Retain old reference bytes at original relative paths so previously loaded
        Skill instructions can still resolve their pinned references next turn.
        No promise of a cross-platform single-syscall nonempty-directory swap.
        """
        existing, managed, old_tree = self.dest.exists(), False, {}
        if existing:
            old_tree = library.manager.tree(self.dest)
            try:
                self.inspect(); managed = True
            except (OSError, ValueError, KeyError):
                need(migrate, 'unmanaged/modified entry: explicit --consent-migration required')
        # No links, reparse points, remote scripts or overwritten historical refs.
        merged = dict(files)
        if existing:
            for rel in old_tree:
                if rel.startswith('references/'):
                    raw = (self.dest / rel).read_bytes()
                    need(rel not in merged or merged[rel] == raw, 'historical reference collision')
                    merged.setdefault(rel, raw)
        self.dest.parent.mkdir(parents=True, exist_ok=True)
        backups = path_checked(self.state / 'backups'); backups.mkdir(exist_ok=True)
        need(self.dest.parent.stat().st_dev == backups.stat().st_dev, 'same filesystem required')
        stage_root = Path(tempfile.mkdtemp(prefix='stage-', dir=self.state))
        staged = stage_root / NAME
        library.write_entry(staged, NAME, merged)
        if manifest:
            r = library.manager.read_json(staged / library.RECEIPT)
            r['beta'] = {'manifest': manifest, 'manifest_sha256': sha(canonical(manifest))}
            atomic_json(staged / library.RECEIPT, r)
        library.installed(staged)
        backup_id = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
        backup = backups / backup_id
        atomic_json(self.journal, {'backup': backup_id, 'managed': managed, 'existing': existing})
        try:
            if existing:
                # Recheck immediately before mutation; complete receipt moves too.
                need(library.manager.tree(self.dest) == old_tree, 'entry changed during staging')
                os.rename(self.dest, backup)
            os.rename(staged, self.dest)
            try:
                self.inspect()
            except Exception:
                os.rename(self.dest, stage_root / 'failed')
                raise
        except BaseException:
            if existing and backup.exists() and not self.dest.exists():
                os.rename(backup, self.dest)
            if self.dest.exists() or not existing:
                self.journal.unlink(missing_ok=True)
            raise
        self.journal.unlink()
        stage_root.rmdir()
        return backup_id if existing else None

    def install_local(self, manifest_path, package_path, *, confirm=False, enable=False,
                      migrate=False, register=True, platform=None, expected_manifest=None):
        need(confirm and enable, 'explicit Beta install and auto-update consent required')
        raw_manifest = Path(manifest_path).read_bytes()
        need(expected_manifest == sha(raw_manifest), 'trusted initial manifest digest required')
        manifest, files = validate_package(raw_manifest, Path(package_path).read_bytes())
        with self.locked():
            need(not self.config.exists(), 'already enrolled; use check/rollback')
            if self.dest.exists():
                try:
                    self.inspect()
                except (OSError, ValueError, KeyError):
                    need(migrate, 'unmanaged/modified entry: explicit --consent-migration required')
            # Stage trusted updater code before changing the discoverable Skill.
            runtime = self.state / 'runtime'
            need(not runtime.exists(), 'existing bootstrap; inspect before enrolling')
            for relative in BOOTSTRAP:
                source = ROOT / relative
                target = path_checked(runtime / relative)
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open('xb') as f:
                    f.write(source.read_bytes())
            backup = None
            published = False
            try:
                backup = self.publish(files, manifest, migrate=migrate)
                published = True
                atomic_json(self.config, {'enabled': False, 'pinned': None, 'repo': REPO,
                                          'channel': 'internal-beta', 'initial_backup': backup,
                                          'codex_executable': str(Path(shutil.which('codex')).resolve()) if shutil.which('codex') else None,
                                          'gh_executable': str(Path(shutil.which('gh')).resolve()) if shutil.which('gh') else None})
                if register:
                    need(self.settings().get('codex_executable') and self.settings().get('gh_executable'), 'Codex and authenticated GitHub CLI required before scheduling')
                    self.schedule(platform=platform)
                c = self.settings(); c['enabled'] = bool(register)
                atomic_json(self.config, c)
            except BaseException:
                if published:
                    failed = self.state / 'backups' / ('failed-install-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ'))
                    os.rename(self.dest, failed)
                    if backup:
                        os.rename(self.state / 'backups' / backup, self.dest)
                # Keep reviewed bootstrap and diagnostics for manual inspection.
                # Any scheduler which managed to start sees disabled configuration.
                if self.config.exists():
                    c = self.settings(); c['enabled'] = False
                    atomic_json(self.config, c)
                raise
            return self.status()

    def status(self):
        r = self.inspect() if self.dest.exists() else None
        c = self.settings()
        return {'skill': NAME, 'version': r.get('beta', {}).get('manifest', {}).get('version', 'legacy') if r else None,
                'installed_path': str(self.dest), 'auto_update': c.get('enabled', False),
                'pinned': c.get('pinned'), 'scheduler': c.get('scheduler', 'not-registered'),
                'backups': sorted(p.name for p in (self.state / 'backups').iterdir()) if (self.state / 'backups').exists() else [],
                'activation': 'next-new-Codex-session', 'host_discovery': 'not-assessed'}

    def control(self, action, value=None):
        with self.locked():
            c = self.settings(); need(c, 'not enrolled')
            if action == 'pause': c['enabled'] = False
            elif action == 'resume':
                need(c.get('scheduler') in ('launchd', 'schtasks'), 'scheduler not registered')
                c['enabled'] = True
            elif action == 'pin':
                need(value == self.status()['version'], 'pin only installed version')
                c['pinned'] = value
            elif action == 'unpin': c['pinned'] = None
            atomic_json(self.config, c)
            return self.status()

    def check(self, *, github=None, scheduled=False, codex_version=None):
        with self.locked():
            c = self.settings(); need(c and c.get('repo') == REPO and c.get('channel') == 'internal-beta', 'not enrolled in trusted channel')
            self.inspect()
            if (scheduled and not c.get('enabled')) or c.get('pinned'):
                return {'status': 'paused-or-pinned', **self.status()}
            observed = codex_version
            if observed is None:
                result = subprocess.run([c.get('codex_executable') or 'codex', '--version'], capture_output=True, text=True, timeout=10)
                need(result.returncode == 0, 'Codex version unavailable')
                observed = result.stdout.strip().removeprefix('codex-cli ')
            need(re.fullmatch(r'\d+\.\d+\.\d+', observed) and tuple(map(int, observed.split('.'))) >= (0, 167, 0), 'incompatible Codex CLI')
            gh = github or GitHub(c.get("gh_executable") or "gh")
            raw, asset, provenance = gh.approved_release()
            m = read_json(raw)
            current = self.status()['version']
            need(m.get('skill') == NAME and m.get('channel') == 'internal-beta', 'untrusted channel')
            if current != 'legacy' and version(m['version']) <= version(current):
                if m['version'] == current:
                    need(sha(canonical(m)) == self.inspect()['beta']['manifest_sha256'], 'same version changed: refuse')
                return {'status': 'current', **self.status()}
            m, files = validate_package(raw, gh.asset(asset))
            backup = self.publish(files, m)
            try:
                atomic_json(self.state / 'last-update.json', {'provenance': provenance, 'version': m['version'], 'backup': backup})
            except BaseException:
                failed = self.state / 'backups' / ('failed-record-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ'))
                os.rename(self.dest, failed)
                os.rename(self.state / 'backups' / backup, self.dest)
                raise
            return {'status': 'updated', **self.status()}

    def rollback(self, backup_id, confirm=False):
        need(confirm and re.fullmatch(r'\d{8}T\d{12}Z', backup_id), 'explicit valid rollback id required')
        with self.locked():
            source = path_checked(self.state / 'backups' / backup_id)
            # Old unmanaged/modified backups are intentionally never auto-restored.
            data = library.manager.tree(source)
            receipt = read_json((source / library.RECEIPT).read_bytes())
            payload = {k: (source/k).read_bytes() for k in data if k != library.RECEIPT}
            need(receipt.get('name') == NAME and receipt.get('files') == library.hashes(payload), 'backup unmanaged/modified; manual restore required')
            m = receipt.get('beta', {}).get('manifest')
            if m:
                need(sha(canonical(m)) == receipt['beta'].get('manifest_sha256') and
                     all(receipt['files'].get(k) == v for k, v in m['files'].items()), 'backup Beta manifest changed')
            self.inspect()
            self.publish(payload, m)
            c = self.settings(); c['enabled'] = False
            c['pinned'] = m['version'] if m else 'legacy'
            atomic_json(self.config, c)
            return self.status()

    def schedule(self, platform=None):
        platform = platform or sys.platform
        script = self.state / 'runtime/distribution/sales_beta.py'
        # Windows pythonw avoids a console at every scheduled check; same interpreter install.
        python = Path(sys.executable).resolve()
        if platform == 'win32' and python.with_name('pythonw.exe').exists():
            python = python.with_name('pythonw.exe')
        args = [str(python), str(script), '--home', str(self.home), 'check', '--scheduled']
        if platform == 'darwin':
            target = path_checked(self.home / 'Library/LaunchAgents/com.zhul.sales-beta.plist')
            need(not target.exists(), 'scheduler already exists; inspect before replacing')
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(plistlib.dumps({'Label':'com.zhul.sales-beta','ProgramArguments':args,
                'StartInterval':3600, 'RunAtLoad':True,
                'StandardOutPath':str(self.state/'scheduler.stdout.log'),
                'StandardErrorPath':str(self.state/'scheduler.stderr.log')}))
            try:
                subprocess.run(['launchctl', 'bootstrap', 'gui/'+str(os.getuid()), str(target)], check=True, capture_output=True)
            except Exception:
                # Preserve failed task definition; no blind overwrite/unload.
                raise
            scheduler = 'launchd'
        elif platform == 'win32':
            root = ET.Element('Task', version='1.2', xmlns='http://schemas.microsoft.com/windows/2004/02/mit/task')
            triggers = ET.SubElement(root,'Triggers'); trigger = ET.SubElement(triggers,'TimeTrigger')
            ET.SubElement(trigger,'StartBoundary').text = datetime.now().replace(microsecond=0).isoformat()
            rep=ET.SubElement(trigger,'Repetition');ET.SubElement(rep,'Interval').text='PT1H'
            ET.SubElement(trigger,'Enabled').text='true'
            principal=ET.SubElement(ET.SubElement(root,'Principals'),'Principal',id='Author')
            ET.SubElement(principal,'LogonType').text='InteractiveToken';ET.SubElement(principal,'RunLevel').text='LeastPrivilege'
            settings=ET.SubElement(root,'Settings');ET.SubElement(settings,'MultipleInstancesPolicy').text='IgnoreNew'
            actions=ET.SubElement(root,'Actions',Context='Author'); ex=ET.SubElement(actions,'Exec')
            ET.SubElement(ex,'Command').text=args[0]
            ET.SubElement(ex,'Arguments').text=subprocess.list2cmdline(args[1:])
            xml=self.state/'task.xml';xml.write_bytes(ET.tostring(root,encoding='utf-16',xml_declaration=True))
            subprocess.run(['schtasks','/Create','/TN','ZHUL-Sales-Beta','/XML',str(xml)],check=True,capture_output=True)
            scheduler = 'schtasks'
        else:
            raise ValueError('automatic scheduling supports macOS/Windows only')
        c = self.settings(); c['scheduler'] = scheduler; atomic_json(self.config, c)


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--home',type=Path,default=Path.home())
    sub=p.add_subparsers(dest='command',required=True)
    a=sub.add_parser('install');a.add_argument('--manifest',type=Path,required=True);a.add_argument('--package',type=Path,required=True)
    a.add_argument('--confirm',action='store_true');a.add_argument('--enable-beta-auto-update',action='store_true')
    a.add_argument('--expected-manifest-sha256',required=True)
    a.add_argument('--consent-migration',action='store_true')
    sub.add_parser('status')
    a=sub.add_parser('check');a.add_argument('--scheduled',action='store_true')
    for cmd in ('pause','resume','unpin'):sub.add_parser(cmd)
    a=sub.add_parser('pin');a.add_argument('--version',required=True)
    a=sub.add_parser('rollback');a.add_argument('--backup',required=True);a.add_argument('--confirm',action='store_true')
    a=p.parse_args(argv)
    try:
        u=Updater(a.home)
        if a.command=='install': result=u.install_local(a.manifest,a.package,confirm=a.confirm,enable=a.enable_beta_auto_update,migrate=a.consent_migration,expected_manifest=a.expected_manifest_sha256)
        elif a.command=='status':result=u.status()
        elif a.command=='check':result=u.check(scheduled=a.scheduled)
        elif a.command=='rollback':result=u.rollback(a.backup,a.confirm)
        else:result=u.control(a.command,getattr(a,'version',None))
        print(json.dumps(result,ensure_ascii=False));return 0
    except (ValueError,OSError,KeyError,TypeError,subprocess.SubprocessError, BadZipFile) as exc:
        # Do not echo remote bodies, tokens or customer content in scheduler logs.
        print(json.dumps({'status':'blocked','reason':str(exc) if isinstance(exc,ValueError) else type(exc).__name__}));return 2

if __name__=='__main__':
    raise SystemExit(main())
