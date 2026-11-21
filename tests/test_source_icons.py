"""Synthetic checks for public catalog resolution and cached phone artwork."""
import concurrent.futures
import contextlib
import io
import json
import os
from pathlib import Path
import plistlib
import subprocess
import time
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import test_codex_bark


ARTWORK = 'https://is1-ssl.mzstatic.com/image/thumb/PublicArtwork/512x512bb.png'


class SourceIconTests(unittest.TestCase):
    setUp = test_codex_bark.NotifierTests.setUp
    tearDown = test_codex_bark.NotifierTests.tearDown

    def app(self, bundle='com.example.Fixture', name='Fixture'):
        app = self.base / (name + '.app')
        (app / 'Contents').mkdir(parents=True, exist_ok=True)
        (app / 'Contents/Info.plist').write_bytes(plistlib.dumps({'CFBundleIdentifier': bundle, 'CFBundleName': name}))
        self.m.add_sources([str(app)])
        return app

    def ready(self):
        return {'status': 'ready', 'provider': 'apple', 'url': ARTWORK}

    def catalog(self, results):
        return subprocess.CompletedProcess([], 0, json.dumps({'results': results}).encode())

    def test_catalog_identity_and_transport_are_bounded_and_public(self):
        with patch.object(self.m.subprocess, 'run', return_value=self.catalog([
            {'bundleId': 'com.example.Wrong', 'trackName': 'Fixture', 'artworkUrl512': ARTWORK},
            {'bundleId': 'com.example.Fixture', 'artworkUrl512': ARTWORK},
        ])) as run:
            self.assertEqual(self.m.lookup_phone_icon('com.example.Fixture'), self.ready())
        argv = run.call_args.args[0]
        self.assertEqual(argv[0:2], ['/usr/bin/curl', '--disable'])
        self.assertIn('bundleId=com.example.Fixture', argv[-1])
        query = parse_qs(urlsplit(argv[-1]).query)
        self.assertEqual(query['entity'], ['macSoftware,software'])
        self.assertEqual(query['bundleId'], ['com.example.Fixture'])
        self.assertNotIn('--location', argv)
        self.assertLessEqual(run.call_args.kwargs['timeout'], 2.3)
        for private in [str(self.base), self.secret, 'trackName', 'Fixture.app']:
            self.assertNotIn(private, str(argv))

    def test_same_name_other_bundle_never_uses_artwork(self):
        with patch.object(self.m.subprocess, 'run', return_value=self.catalog([
            {'bundleId': 'com.example.Other', 'trackName': 'Fixture', 'artworkUrl512': ARTWORK}])):
            self.assertEqual(self.m.lookup_phone_icon('com.example.Fixture'), {'status': 'missing', 'provider': 'none'})

    def test_catalog_failure_and_oversized_response_are_unavailable(self):
        responses = [subprocess.CompletedProcess([], 0, b'X' * 262145),
                     subprocess.CompletedProcess([], 0, b'not-json'),
                     subprocess.CompletedProcess([], 0, b'{"results":null}'),
                     subprocess.CompletedProcess([], 28, b''),
                     subprocess.TimeoutExpired('curl', 2)]
        for response in responses:
            with self.subTest(response=type(response)):
                with patch.object(self.m.subprocess, 'run', **({'side_effect': response} if isinstance(response, Exception) else {'return_value': response})):
                    self.assertEqual(self.m.lookup_phone_icon('com.example.Fixture'), {'status': 'unavailable', 'provider': 'none'})

    def test_artwork_only_accepts_clean_apple_https_url(self):
        for value in ['http://is1.mzstatic.com/image.png', 'file:///tmp/icon.png', 'data:image/png;base64,FAKE',
                      'https://example.test/icon.png', 'https://evil-mzstatic.com/icon.png',
                      ARTWORK + '?token=PRIVATE', ARTWORK + '#PRIVATE',
                      'https://user:password@is1.mzstatic.com/icon.png', 'https://is1.mzstatic.com:8443/icon.png',
                      'https://is1.mzstatic.com/with space.png']:
            self.assertIsNone(self.m.phone_icon_url(value, 'apple'))
        self.assertEqual(self.m.phone_icon_url(ARTWORK, 'apple'), ARTWORK)

    def test_verified_bundle_only_no_guesses_from_app_name(self):
        bad = self.app(bundle='invalid', name='Codex')
        entry = next(x for x in self.m.source_list() if x.get('path') == str(bad.resolve()))
        with patch.object(self.m, 'lookup_phone_icon') as lookup:
            out = self.m.refresh_phone_icons(entry['id'])
            lookup.assert_not_called()
        self.assertEqual(out['icons'][entry['id']]['status'], 'missing')
        entry['id'] = 'com.example.Imposter'
        self.assertIsNone(self.m.source_bundle_id(entry))
        with patch.object(self.m.subprocess, 'run') as run:
            self.assertEqual(self.m.lookup_phone_icon('bad&token=PRIVATE')['status'], 'missing')
            run.assert_not_called()

    def test_new_app_resolves_once_and_snapshot_has_no_url(self):
        self.app()
        with patch.object(self.m, 'lookup_phone_icon', return_value=self.ready()) as lookup:
            first = self.m.refresh_phone_icons('com.example.Fixture')
            second = self.m.refresh_phone_icons('com.example.Fixture')
            lookup.assert_called_once_with('com.example.Fixture', timeout=lookup.call_args.kwargs['timeout'])
        self.assertEqual(first, second)
        source = next(x for x in self.m.source_list() if x['id'] == 'com.example.Fixture')
        self.assertEqual(source['phone_icon'], {'status': 'ready', 'provider': 'apple'})
        snapshot = self.m.snapshot('panel')
        self.assertNotIn(ARTWORK, json.dumps(snapshot))
        self.assertEqual(self.m.PHONE_ICONS.stat().st_mode & 0o777, 0o600)
        self.assertNotIn(self.secret, self.m.PHONE_ICONS.read_text())

    def test_negative_cache_and_explicit_refresh(self):
        self.app()
        with patch.object(self.m, 'lookup_phone_icon', return_value={'status': 'missing', 'provider': 'none'}) as lookup:
            self.m.refresh_phone_icons('com.example.Fixture')
            self.m.refresh_phone_icons('com.example.Fixture')
            self.assertEqual(lookup.call_count, 1)
            self.m.refresh_phone_icons('com.example.Fixture', force=True)
            self.assertEqual(lookup.call_count, 2)

    def test_transient_refresh_keeps_known_url(self):
        self.app()
        with patch.object(self.m, 'lookup_phone_icon', return_value=self.ready()):
            self.m.refresh_phone_icons('com.example.Fixture')
        with patch.object(self.m, 'lookup_phone_icon', return_value={'status': 'unavailable', 'provider': 'none'}):
            self.m.refresh_phone_icons('com.example.Fixture', force=True)
        self.assertEqual(self.m.cached_phone_icon('com.example.Fixture'), ARTWORK)

    def test_existing_sources_backfill_preserves_all_preferences(self):
        self.app()
        self.m.change_source('com.example.Fixture', enabled=False)
        self.m.set_route('com.example.Fixture', {'mode': 'selected', 'device_ids': ['primary']})
        self.m.set_source_mute('com.example.Fixture', 900)
        before = {p: p.read_bytes() for p in [self.m.SOURCES, self.m.RULES, self.m.CONFIG]}
        with patch.object(self.m, 'lookup_phone_icon', return_value=self.ready()):
            self.m.refresh_phone_icons()
        self.assertEqual(before, {p: p.read_bytes() for p in before})
        self.assertEqual(self.m.cached_phone_icon('com.example.Fixture'), ARTWORK)
        self.app()
        self.assertFalse(next(x for x in self.m.source_list() if x['id'] == 'com.example.Fixture')['enabled'])

    def test_sender_has_no_discovery_or_fetch_and_all_devices_share_cache(self):
        self.app()
        with patch.object(self.m, 'lookup_phone_icon', return_value=self.ready()):
            self.m.refresh_phone_icons('com.example.Fixture')
        second = self.m.add_device('https://example.test/SECOND_FAKE_KEY', 'fixture')['id']
        self.m.set_route('com.example.Fixture', {'mode': 'selected', 'device_ids': ['primary', second]})
        response = subprocess.CompletedProcess([], 0, b'{"code":200}\n200')
        with patch.object(self.m, 'lookup_phone_icon', side_effect=AssertionError('sender discovery')), patch.object(self.m.subprocess, 'run', return_value=response) as run:
            self.assertEqual(self.m.deliver({'kind': 'source_test', 'source_id': 'com.example.Fixture', 'session': 's', 'fingerprint': 'f'}, force=True), 'accepted')
        self.assertEqual(run.call_count, 2)
        for call in run.call_args_list:
            self.assertEqual(json.loads(call.kwargs['input'])['icon'], ARTWORK)
            self.assertIn('/push', call.args[0][-1])
        self.assertNotIn(ARTWORK, self.m.LOG.read_text())

    def test_wrong_identity_or_builtin_alias_in_cache_is_not_used(self):
        for record in [
            {'status': 'ready', 'provider': 'apple', 'url': ARTWORK, 'bundle_id': 'com.example.Other'},
            {'status': 'ready', 'provider': 'builtin', 'url': self.m.SOURCE_ICONS['codex'], 'bundle_id': 'com.example.Fixture'},
        ]:
            self.m.atomic_json(self.m.PHONE_ICONS, {'version': 1, 'icons': {'com.example.Fixture': record}})
            self.assertIsNone(self.m.cached_phone_icon('com.example.Fixture'))
            self.assertNotEqual(self.m.phone_icon_metadata('com.example.Fixture')['status'], 'ready')

    def test_corrupt_or_unsafe_cache_cannot_produce_a_private_url(self):
        self.m.atomic_json(self.m.PHONE_ICONS, {'version': 1, 'icons': {'com.example.Fixture': {'status': 'ready', 'provider': 'apple', 'url': 'https://example.test/PRIVATE'}}})
        self.assertIsNone(self.m.cached_phone_icon('com.example.Fixture'))
        self.m.PHONE_ICONS.write_text('broken')
        self.assertEqual(self.m.read_phone_icons(), {})
        self.m.PHONE_ICONS.unlink()
        self.m.PHONE_ICONS.symlink_to(self.m.CONFIG)
        self.assertEqual(self.m.read_phone_icons(), {})

    def test_older_lookup_does_not_overwrite_newer_finished_refresh(self):
        self.app()
        new_url = ARTWORK.replace('512x512', '1024x1024')
        def resolve(*args, **kwargs):
            self.m.atomic_json(self.m.PHONE_ICONS, {'version': 1, 'icons': {
                'com.example.Fixture': {'status': 'ready', 'provider': 'apple', 'url': new_url,
                                        'bundle_id': 'com.example.Fixture', 'checked_at': time.time() + 1}}})
            return self.ready()
        with patch.object(self.m, 'lookup_phone_icon', side_effect=resolve):
            self.m.refresh_phone_icons('com.example.Fixture')
        self.assertEqual(self.m.cached_phone_icon('com.example.Fixture'), new_url)

    def test_maintenance_does_not_create_files_on_ordinary_snapshot(self):
        with patch.object(self.m, 'lookup_phone_icon', side_effect=AssertionError('snapshot discovery')):
            self.m.snapshot('panel')
        self.assertFalse(self.m.PHONE_ICONS.exists())

    def test_cli_add_and_refresh_are_nonblocking_safe_json_protocol(self):
        self.app()
        with patch.object(self.m, 'lookup_phone_icon', return_value=self.ready()):
            self.m.refresh_phone_icons('com.example.Fixture')
        result = subprocess.run(['/usr/bin/python3', str(self.base / 'bark.py'), 'source-icons-refresh', '--source-id', 'com.example.Fixture', '--with-snapshot'], capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 0)
        out = json.loads(result.stdout)
        self.assertTrue(out['ok'])
        self.assertIn('snapshot', out)
        self.assertNotIn(self.secret, result.stdout)
        self.assertNotIn(ARTWORK, result.stdout)

    def test_cli_add_automatically_resolves_saved_source_and_failure_stays_successful(self):
        app = self.base / 'NewApp.app'
        (app / 'Contents').mkdir(parents=True)
        (app / 'Contents/Info.plist').write_bytes(plistlib.dumps({'CFBundleIdentifier': 'com.example.NewApp', 'CFBundleName': 'NewApp'}))
        incoming = lambda: io.TextIOWrapper(io.BytesIO(json.dumps({'paths': [str(app)]}).encode()))
        for failure in (False, True):
            output = io.StringIO()
            args = {'side_effect': RuntimeError('synthetic lookup unavailable')} if failure else {'return_value': self.ready()}
            with patch.object(self.m.sys, 'argv', ['bark.py', 'source-add']), patch.object(self.m.sys, 'stdin', incoming()), \
                 patch.object(self.m, 'lookup_phone_icon', **args) as lookup, contextlib.redirect_stdout(output):
                if failure:
                    self.m.PHONE_ICONS.unlink(missing_ok=True)
                self.m.main()
            self.assertTrue(json.loads(output.getvalue())['ok'])
            self.assertEqual(json.loads(output.getvalue())['added'], ['com.example.NewApp'])
            self.assertEqual(lookup.call_count, 1)
            self.assertIn('com.example.NewApp', [item['id'] for item in self.m.source_list()])
            self.assertNotIn(self.secret, output.getvalue())

    def test_source_changes_never_persist_derived_phone_metadata(self):
        self.app()
        with patch.object(self.m, 'lookup_phone_icon', return_value=self.ready()):
            self.m.refresh_phone_icons('com.example.Fixture')
        self.m.change_source('com.example.Fixture', enabled=False)
        self.assertNotIn('phone_icon', self.m.SOURCES.read_text())
        self.assertEqual(self.m.cached_phone_icon('com.example.Fixture'), ARTWORK)

    def test_maintenance_budget_defers_unstarted_work_without_querying_in_sender(self):
        self.app()
        with patch.object(self.m, 'PHONE_ICON_BUDGET', 0), patch.object(self.m, 'lookup_phone_icon') as lookup:
            result = self.m.refresh_phone_icons('com.example.Fixture')
            lookup.assert_not_called()
        self.assertTrue(result['ok'])
        self.assertEqual(result['icons']['com.example.Fixture']['status'], 'pending')

    def test_native_logical_source_resolves_exact_verified_bundle_and_decorates_path(self):
        app = self.base / 'Native Shortcuts.app'
        (app / 'Contents').mkdir(parents=True)
        (app / 'Contents/Info.plist').write_bytes(plistlib.dumps({'CFBundleIdentifier': 'com.apple.shortcuts'}))
        self.m.modify_sources(lambda entries: entries.append({'id': 'shortcuts', 'name': '快捷指令', 'type': 'builtin', 'enabled': True, 'status': 'connected'}))
        binding = {'bundle_id': 'com.apple.shortcuts', 'path': str(app)}
        with patch.dict(self.m.NATIVE_SOURCE_APPS, {'shortcuts': binding}), patch.object(self.m, 'lookup_phone_icon', return_value=self.ready()) as lookup:
            result = self.m.refresh_phone_icons('shortcuts')
            lookup.assert_called_once_with('com.apple.shortcuts', timeout=lookup.call_args.kwargs['timeout'])
            self.assertEqual(result['icons']['shortcuts'], {'status': 'ready', 'provider': 'apple'})
            self.assertEqual(self.m.cached_phone_icon('shortcuts'), ARTWORK)
            row = next(x for x in self.m.source_list() if x['id'] == 'shortcuts')
            self.assertEqual(row['path'], str(app))
            self.assertEqual(row['phone_icon']['status'], 'ready')
            self.m.change_source('shortcuts', enabled=False)
        saved = json.loads(self.m.SOURCES.read_text())
        source = next(x for x in saved['sources'] if x['id'] == 'shortcuts')
        self.assertNotIn('path', source)
        self.assertNotIn('phone_icon', source)
        self.assertEqual(self.m.read_phone_icons()['shortcuts']['bundle_id'], 'com.apple.shortcuts')

    def test_logical_source_cache_requires_actual_bound_bundle_not_source_label(self):
        for bundle, ready in [('com.apple.shortcuts', True), ('shortcuts', False), ('com.example.Other', False)]:
            self.m.atomic_json(self.m.PHONE_ICONS, {'version': 1, 'icons': {'shortcuts': {
                'status': 'ready', 'provider': 'apple', 'url': ARTWORK, 'bundle_id': bundle}}})
            self.assertEqual(self.m.cached_phone_icon('shortcuts'), ARTWORK if ready else None)
        self.m.atomic_json(self.m.PHONE_ICONS, {'version': 1, 'icons': {'fake-shortcuts': {
            'status': 'ready', 'provider': 'apple', 'url': ARTWORK, 'bundle_id': 'com.apple.shortcuts'}}})
        self.assertIsNone(self.m.cached_phone_icon('fake-shortcuts'))

    def test_native_binding_rejects_changed_metadata_and_unbound_template(self):
        app = self.base / 'Native Shortcuts.app'
        (app / 'Contents').mkdir(parents=True)
        (app / 'Contents/Info.plist').write_bytes(plistlib.dumps({'CFBundleIdentifier': 'com.example.Imposter'}))
        self.m.modify_sources(lambda entries: entries.extend([
            {'id': 'shortcuts', 'name': '快捷指令', 'type': 'builtin', 'enabled': True},
            {'id': 'fake-shortcuts', 'name': '快捷指令', 'type': 'builtin', 'path': str(app), 'enabled': True}]))
        with patch.dict(self.m.NATIVE_SOURCE_APPS, {'shortcuts': {'bundle_id': 'com.apple.shortcuts', 'path': str(app)}}), patch.object(self.m, 'lookup_phone_icon') as lookup:
            result = self.m.refresh_phone_icons('shortcuts')
            self.assertEqual(result['icons']['shortcuts']['status'], 'missing')
            self.assertIsNone(self.m.source_bundle_id({'id': 'fake-shortcuts', 'type': 'builtin', 'path': str(app)}))
            self.assertIsNone(self.m.source_bundle_id({'id': 'shortcuts', 'type': 'application', 'path': str(app)}))
            self.assertNotIn('path', next(x for x in self.m.source_list() if x['id'] == 'shortcuts'))
            lookup.assert_not_called()

    def test_native_binding_uses_configured_location_without_source_path_override(self):
        app = self.base / 'Native Shortcuts.app'
        (app / 'Contents').mkdir(parents=True)
        (app / 'Contents/Info.plist').write_bytes(plistlib.dumps({'CFBundleIdentifier': 'com.apple.shortcuts'}))
        source = {'id': 'shortcuts', 'type': 'builtin', 'path': '/private/FAKE/Shortcuts.app'}
        with patch.dict(self.m.NATIVE_SOURCE_APPS, {'shortcuts': {'bundle_id': 'com.apple.shortcuts', 'path': str(app)}}):
            self.assertEqual(self.m.source_bundle_id(source), 'com.apple.shortcuts')
            self.assertIsNone(self.m.source_bundle_id({'id': 'claude-code', 'type': 'builtin', 'path': str(app)}))


    def test_production_shortcuts_template_resolves_and_sends_without_persisting_derived_path(self):
        app = self.base / 'Native Shortcuts.app'
        (app / 'Contents').mkdir(parents=True)
        (app / 'Contents/Info.plist').write_bytes(plistlib.dumps({'CFBundleIdentifier': 'com.apple.shortcuts'}))
        self.assertTrue(self.m.enable_template('shortcuts')['ok'])
        source = next(x for x in self.m._source_entries() if x['id'] == 'shortcuts')
        self.assertEqual(source['type'], 'application')
        self.assertNotIn('path', source)
        before = self.m.SOURCES.read_bytes()
        binding = {'bundle_id': 'com.apple.shortcuts', 'path': str(app)}
        with patch.dict(self.m.NATIVE_SOURCE_APPS, {'shortcuts': binding}), patch.object(self.m, 'lookup_phone_icon', return_value=self.ready()) as lookup:
            result = self.m.refresh_phone_icons('shortcuts')
            lookup.assert_called_once_with('com.apple.shortcuts', timeout=lookup.call_args.kwargs['timeout'])
            self.assertEqual(result['icons']['shortcuts'], {'status': 'ready', 'provider': 'apple'})
            row = next(x for x in self.m.source_list() if x['id'] == 'shortcuts')
            self.assertEqual(row['path'], str(app))
            self.assertEqual(row['phone_icon']['status'], 'ready')
            self.assertEqual(self.m.SOURCES.read_bytes(), before)
            reply = subprocess.CompletedProcess([], 0, b'{"code":200}\n200')
            with patch.object(self.m.subprocess, 'run', return_value=reply) as send:
                self.assertEqual(self.m.deliver({'kind': 'source_test', 'source_id': 'shortcuts', 'session': 's', 'fingerprint': 'f'}, force=True), 'accepted')
            self.assertEqual(json.loads(send.call_args.kwargs['input'])['icon'], ARTWORK)
            self.m.change_source('shortcuts', enabled=False)
        saved = next(x for x in self.m._source_entries() if x['id'] == 'shortcuts')
        self.assertNotIn('path', saved)
        self.assertNotIn('phone_icon', saved)
        self.assertEqual(self.m.read_phone_icons()['shortcuts']['bundle_id'], 'com.apple.shortcuts')

    def test_pathful_application_cannot_borrow_logical_binding_even_when_native_bundle_matches(self):
        app = self.base / 'Native Shortcuts.app'
        (app / 'Contents').mkdir(parents=True)
        (app / 'Contents/Info.plist').write_bytes(plistlib.dumps({'CFBundleIdentifier': 'com.apple.shortcuts'}))
        with patch.dict(self.m.NATIVE_SOURCE_APPS, {'shortcuts': {'bundle_id': 'com.apple.shortcuts', 'path': str(app)}}):
            self.assertEqual(self.m.source_bundle_id({'id': 'shortcuts', 'type': 'application'}), 'com.apple.shortcuts')
            for path in [str(app), '', None, '/private/FAKE/Shortcuts.app']:
                self.assertIsNone(self.m.source_bundle_id({'id': 'shortcuts', 'type': 'application', 'path': path}))
