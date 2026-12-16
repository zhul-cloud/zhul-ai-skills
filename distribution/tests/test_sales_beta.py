"""Offline updater invariants. No network, scheduler registration or model use."""
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'distribution'))
import sales_beta as beta
import install


def fixture(n=1, content=None):
    v = 'v0.1.0-beta.' + str(n)
    files = {'SKILL.md': ('---\nname: zhul-sales-assistant\ndescription: Synthetic fixture\n---\nRead references/releases/' + v + '/test.md\n').encode(),
             'references/releases/'+v+'/test.md': content or ('synthetic-'+str(n)).encode()}
    return pack(v, files)


def pack(v, files):
    b=io.BytesIO()
    with ZipFile(b,'w') as z:
        for k,raw in files.items():z.writestr(beta.NAME+'/'+k,raw)
    raw=b.getvalue()
    m={'protocol':'zhul-sales-beta-v1','skill':beta.NAME,'version':v,'channel':'internal-beta',
       'source_commit':'a'*40,'minimum_codex':'0.167.0','minimum_updater':1,'permissions':beta.PERMISSIONS,
       'package':beta.NAME+'-'+v+'.zip','package_sha256':beta.sha(raw),'files':install.hashes(files)}
    return beta.canonical(m),raw


class FakeGitHub:
    def __init__(self,n=2):self.raw,self.zip=fixture(n);self.calls=0
    def approved_release(self):self.calls+=1;return self.raw,{}, {'test':'offline-only'}
    def asset(self,a):return self.zip


class UpdateTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.home=Path(self.tmp.name).resolve();self.u=beta.Updater(self.home)
        self.manifest,self.package=fixture()
        self.mp=self.home/'manifest.json';self.mp.write_bytes(self.manifest)
        self.zp=self.home/'package.zip';self.zp.write_bytes(self.package)

    def enroll(self):
        return self.u.install_local(self.mp,self.zp,confirm=True,enable=True,register=False,expected_manifest=beta.sha(self.manifest))

    def test_install_canonical_and_local_receipt(self):
        r=self.enroll();self.assertEqual(r['skill'],'zhul-sales-assistant');self.assertEqual(r['version'],'v0.1.0-beta.1')
        self.assertFalse(r['auto_update']);self.assertEqual(r['scheduler'],'not-registered')
        self.assertTrue((self.u.state/'runtime/install.py').is_file())
        # Reviewable runtime actually executes without source checkout access.
        result=subprocess.run([sys.executable,str(self.u.state/'runtime/install.py'),'beta','--home',str(self.home),'status'],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr);self.assertIn('v0.1.0-beta.1',result.stdout)

    def test_library_replace_cannot_bypass_beta_channel(self):
        self.enroll();before=install.manager.tree(self.u.dest)
        result=subprocess.run([sys.executable,str(ROOT/'install.py'),'install','--host','codex',
            '--scope','project','--project',str(self.home),'--select',beta.NAME,'--allow-draft','--confirm','--replace-existing'],capture_output=True,text=True)
        self.assertEqual(result.returncode,2,result.stdout)
        self.assertIn('Beta-enrolled',result.stdout)
        self.assertEqual(install.manager.tree(self.u.dest),before)

    def test_no_implicit_enrollment(self):
        with self.assertRaises(ValueError):self.u.install_local(self.mp,self.zp,confirm=True,enable=False)
        self.assertFalse(self.u.dest.exists())

    def test_managed_legacy_migration_preserves_other_skills(self):
        self.u.dest.parent.mkdir(parents=True)
        old={'SKILL.md':b'old','references/old.md':b'preserve'}
        install.write_entry(self.u.dest,beta.NAME,old)
        other=self.u.dest.parent/'other';other.mkdir();(other/'file').write_text('other')
        r=self.enroll();backup=self.u.state/'backups'/r['backups'][0]
        self.assertEqual((backup/'SKILL.md').read_bytes(),b'old')
        self.assertTrue((backup/install.RECEIPT).is_file())
        self.assertEqual((other/'file').read_text(),'other')
        self.assertEqual((self.u.dest/'references/old.md').read_bytes(),b'preserve')

    def test_modified_or_unmanaged_needs_explicit_consent(self):
        self.u.dest.mkdir(parents=True);(self.u.dest/'SKILL.md').write_text('user edit')
        with self.assertRaises(ValueError):self.enroll()
        self.assertEqual((self.u.dest/'SKILL.md').read_text(),'user edit')
        r=self.u.install_local(self.mp,self.zp,confirm=True,enable=True,migrate=True,register=False,expected_manifest=beta.sha(self.manifest))
        self.assertTrue(r['backups']);backup=self.u.state/'backups'/r['backups'][0]
        self.assertEqual((backup/'SKILL.md').read_text(),'user edit')

    def test_update_backup_pinned_refs_and_rollback(self):
        self.enroll();old=(self.u.dest/'SKILL.md').read_bytes()
        r=self.u.check(github=FakeGitHub(),codex_version='0.167.0')
        self.assertEqual(r['status'],'updated')
        self.assertTrue((self.u.dest/'references/releases/v0.1.0-beta.1/test.md').is_file())
        r=self.u.rollback(r['backups'][0],confirm=True)
        self.assertEqual(r['version'],'v0.1.0-beta.1');self.assertFalse(r['auto_update'])
        self.assertEqual(r['pinned'],'v0.1.0-beta.1');self.assertEqual((self.u.dest/'SKILL.md').read_bytes(),old)

    def test_failed_update_record_restores_previous_version(self):
        self.enroll();before=install.manager.tree(self.u.dest)
        original=beta.atomic_json
        def fail(path,value):
            if Path(path).name=='last-update.json':raise PermissionError('record denied')
            return original(path,value)
        with patch.object(beta,'atomic_json',side_effect=fail):
            with self.assertRaises(PermissionError):
                self.u.check(github=FakeGitHub(),codex_version='0.167.0')
        self.assertEqual(install.manager.tree(self.u.dest),before)

    def test_bad_download_retains_installed(self):
        self.enroll();before=install.manager.tree(self.u.dest);g=FakeGitHub();g.zip=b'bad'
        with self.assertRaises(ValueError):self.u.check(github=g,codex_version='0.167.0')
        self.assertEqual(install.manager.tree(self.u.dest),before)

    def test_permissions_and_executable_payload_fail_closed(self):
        m=json.loads(self.manifest);m['permissions']='crm-write'
        with self.assertRaises(ValueError):beta.validate_package(beta.canonical(m),self.package)
        files={'SKILL.md':b'---\nname: zhul-sales-assistant\n---\n','scripts/run.py':b'print(1)'}
        raw,z=pack('v0.1.0-beta.1',files)
        with self.assertRaises(ValueError):beta.validate_package(raw,z)

    def test_traversal_duplicate_and_link_rejected(self):
        for rel in ('../escape.md','references/releases/v0.1.0-beta.1/../../escape.md','references\\bad.md'):
            raw,z=pack('v0.1.0-beta.1',{'SKILL.md':b'entry',rel:b'bad'})
            with self.assertRaises(ValueError):beta.validate_package(raw,z)

    def test_stage_publish_permission_failure_restores_old(self):
        self.enroll();before=install.manager.tree(self.u.dest);original=os.rename
        def fail(source,dest):
            if Path(source).name==beta.NAME and Path(dest)==self.u.dest:
                raise PermissionError('simulated publication denied')
            return original(source,dest)
        with patch.object(beta.os,'rename',side_effect=fail):
            with self.assertRaises(PermissionError):self.u.check(github=FakeGitHub(),codex_version='0.167.0')
        self.assertEqual(install.manager.tree(self.u.dest),before)

    def test_interrupted_gap_recovers_original_receipt(self):
        self.enroll();before=install.manager.tree(self.u.dest)
        backup_id='20261121T010203123456Z';backup=self.u.state/'backups'/backup_id
        os.rename(self.u.dest,backup)
        beta.atomic_json(self.u.journal,{'backup':backup_id,'managed':True,'existing':True})
        with self.u.locked():pass
        self.assertEqual(install.manager.tree(self.u.dest),before)

    def test_lock_prevents_concurrent_updater(self):
        self.enroll()
        with self.u.locked():
            with self.assertRaises(OSError):
                with self.u.locked():pass

    def test_local_edits_block_automatic_update(self):
        self.enroll();(self.u.dest/'SKILL.md').write_text('modified')
        with self.assertRaises(ValueError):self.u.check(github=FakeGitHub(),codex_version='0.167.0')
        self.assertEqual((self.u.dest/'SKILL.md').read_text(),'modified')

    def test_pause_pin_and_scheduled_no_network(self):
        self.enroll();g=FakeGitHub()
        r=self.u.check(github=g,scheduled=True,codex_version='0.167.0')
        self.assertEqual(r['status'],'paused-or-pinned');self.assertEqual(g.calls,0)
        self.u.control('pin','v0.1.0-beta.1')
        self.u.check(github=g,codex_version='0.167.0');self.assertEqual(g.calls,0)
        self.u.control('unpin');self.u.control('pause')

    def test_same_version_changed_and_incompatible_host_block(self):
        self.enroll();g=FakeGitHub(1);m=json.loads(g.raw);m['source_commit']='b'*40;g.raw=beta.canonical(m)
        with self.assertRaises(ValueError):self.u.check(github=g,codex_version='0.167.0')
        with self.assertRaises(ValueError):self.u.check(github=FakeGitHub(),codex_version='0.100.0')

    def test_unrelated_symlink_does_not_block_but_target_link_does(self):
        self.u.dest.parent.mkdir(parents=True);(self.u.dest.parent/'unrelated').symlink_to(self.home)
        self.enroll()
        target=self.home/'linked-home';target.symlink_to(self.home,target_is_directory=True)
        with self.assertRaises(ValueError):beta.Updater(target)

    @patch.object(beta.os,'getuid',new=lambda: 501,create=True)
    def test_scheduler_mac_arguments_no_shell(self):
        self.enroll()
        with patch.object(beta.subprocess,'run') as run:
            self.u.schedule(platform='darwin')
        self.assertEqual(run.call_args.args[0][0:3],['launchctl','bootstrap','gui/501'])
        self.assertEqual(self.u.settings()['scheduler'],'launchd')
        self.assertTrue((self.home/'Library/LaunchAgents/com.zhul.sales-beta.plist').is_file())

    def test_enrollment_scheduler_failure_restores_managed_legacy(self):
        self.u.dest.parent.mkdir(parents=True)
        install.write_entry(self.u.dest,beta.NAME,{'SKILL.md':b'legacy'})
        before=install.manager.tree(self.u.dest)
        with (patch.object(beta.shutil,'which',return_value=sys.executable),
              patch.object(self.u,'schedule',side_effect=OSError('denied')) as schedule):
            with self.assertRaises(OSError):
                self.u.install_local(self.mp,self.zp,confirm=True,enable=True,
                                     expected_manifest=beta.sha(self.manifest))
        schedule.assert_called_once()
        self.assertEqual(install.manager.tree(self.u.dest),before)
        self.assertFalse(self.u.settings()['enabled'])

    def test_scheduler_windows_xml_no_privilege_or_shell(self):
        self.enroll()
        with patch.object(beta.subprocess,'run') as run:
            self.u.schedule(platform='win32')
        args=run.call_args.args[0]
        self.assertEqual(args[:2],['schtasks','/Create'])
        self.assertNotIn('/F',args)
        xml=(self.u.state/'task.xml').read_text(encoding='utf-16')
        self.assertIn('LeastPrivilege',xml);self.assertIn('InteractiveToken',xml)
        self.assertNotIn('powershell',xml)

    def test_initial_manifest_digest_must_be_trusted(self):
        with self.assertRaises(ValueError):
            self.u.install_local(self.mp,self.zp,confirm=True,enable=True,
                                 expected_manifest='0'*64)
        self.assertFalse(self.u.dest.exists())

    @patch.object(beta.os,'getuid',new=lambda: 501,create=True)
    def test_scheduler_failure_does_not_enable(self):
        self.enroll()
        with patch.object(beta.subprocess,'run',side_effect=OSError('denied')):
            with self.assertRaises(OSError):self.u.schedule(platform='darwin')
        self.assertFalse(self.u.settings()['enabled'])


class ApprovalTests(unittest.TestCase):
    repo={'id':1457723151,'full_name':beta.REPO,'owner':{'id':131134476},'private':False}

    def test_wrong_or_incomplete_repository_stops_before_release_lookup(self):
        g=beta.GitHub()
        for change in ({'id':1},{'owner':{'id':2}},{'full_name':'other/repo'},{'private':None}):
            with self.subTest(change=change), patch.object(g,'get',return_value={**self.repo,**change}) as get:
                with self.assertRaisesRegex(ValueError,'repository identity'):g.approved_release()
                get.assert_called_once_with('repos/'+beta.REPO)

    def test_authenticated_owner_approval_binds_manifest(self):
        raw,z=fixture();digest=beta.sha(raw)
        release={'draft':False,'prerelease':True,'tag_name':'v0.1.0-beta.1','id':8,
                 'body':'ZHUL_BETA_APPROVAL_COMMENT_ID=123',
                 'assets':[{'name':'manifest.json','id':1,'size':len(raw)},
                           {'name':json.loads(raw)['package'],'id':2,'size':len(z)}]}
        def responses(endpoint,binary=False):
            if endpoint == 'repos/'+beta.REPO:return self.repo
            if 'releases?' in endpoint:return [release]
            if '/issues/comments/' in endpoint:return {'user':{'login':beta.OWNER,'id':131134476},'body':'ZHUL_BETA_APPROVED_MANIFEST_SHA256='+digest}
            if endpoint.endswith('/1'):return raw
            raise AssertionError(endpoint)
        g=beta.GitHub()
        with patch.object(g,'get',side_effect=responses):
            m,a,p=g.approved_release();self.assertEqual(m,raw);self.assertEqual(p['owner'],beta.OWNER)
        def forged(endpoint,binary=False):
            if '/issues/comments/' in endpoint:return {'user':{'login':'attacker'},'body':'ZHUL_BETA_APPROVED_MANIFEST_SHA256='+digest}
            return responses(endpoint,binary)
        with patch.object(g,'get',side_effect=forged):
            with self.assertRaises(ValueError):g.approved_release()

        with patch.object(g,'get',side_effect=responses), patch.object(g,'asset',return_value=raw+b' '):
            with self.assertRaisesRegex(ValueError,'digest mismatch'):g.approved_release()

        def reused_login(endpoint,binary=False):
            data=responses(endpoint,binary)
            if '/issues/comments/' in endpoint:data['user']['id']=1
            return data
        with patch.object(g,'get',side_effect=reused_login):
            with self.assertRaisesRegex(ValueError,'not by owner'):g.approved_release()
        with patch.object(self,'repo',dict(self.repo,private=True)), patch.object(g,'get',side_effect=responses):
            self.assertEqual(g.approved_release()[0],raw)

    def test_no_approval_or_draft_rejected(self):
        g=beta.GitHub()
        draft={'draft':True,'prerelease':True,'tag_name':'v0.1.0-beta.1',
               'body':'ZHUL_BETA_APPROVAL_COMMENT_ID=123'}
        for releases in ([],[draft],[dict(draft,draft=False,body='')]):
            with patch.object(g,'get',side_effect=[self.repo,releases]):
                with self.assertRaisesRegex(ValueError,'no approved'):g.approved_release()

if __name__=='__main__':unittest.main()
