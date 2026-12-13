import io
import json
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from inspect_plugin import inspect_plugin


class InspectPluginTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.plugin = self.root / 'plugin-example'
        self.plugin.mkdir()

    def write(self, name, content='export default {};\n'):
        target = self.plugin / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8')

    def fixture(self, clients=('client', 'client-v2'), built=True):
        self.write('package.json', json.dumps({
            'name': 'plugin-example', 'version': '1.0.0',
            'main': 'dist/server/index.js', 'files': ['dist', '*.js'],
            'nocobase': {'supportedVersions': ['2.x'], 'editionLevel': 0},
        }))
        self.write('src/server/index.ts')
        self.write('server.js', "module.exports = require('./dist/server/index.js');\n")
        for lane in clients:
            self.write(f'src/{lane}/index.tsx')
            self.write(f'{lane}.js', f"module.exports = require('./dist/{lane}/index.js');\n")
            if built:
                self.write(f'dist/{lane}/index.js')
        for locale in ('en-US', 'zh-CN'):
            self.write(f'src/locale/{locale}.json', '{"Example": "Example"}')
            if built:
                self.write(f'dist/locale/{locale}.json', '{"Example": "Example"}')
        if built:
            self.write('dist/server/index.js')
            self.write('dist/externalVersion.js', 'module.exports = {};\n')

    def pack(self, prefix='package/', omit=(), version=None, unsafe=False, mode='w:gz'):
        archive = self.root / 'example.tgz'
        with tarfile.open(archive, mode) as tar:
            for file in self.plugin.rglob('*'):
                if not file.is_file():
                    continue
                name = file.relative_to(self.plugin).as_posix()
                if name in omit:
                    continue
                data = file.read_bytes()
                if name == 'package.json' and version is not None:
                    manifest = json.loads(data)
                    manifest['version'] = version
                    data = json.dumps(manifest).encode()
                info = tarfile.TarInfo(prefix + name)
                info.size = len(data)
                tar.addfile(info, io.BytesIO(data))
            if unsafe:
                info = tarfile.TarInfo('../outside.txt')
                info.size = 1
                tar.addfile(info, io.BytesIO(b'x'))
        return archive

    def run_cli(self, archive):
        script = Path(__file__).resolve().parents[1] / 'inspect_plugin.py'
        return subprocess.run(
            [sys.executable, '-B', str(script), '--plugin', str(self.plugin), '--archive', str(archive)],
            capture_output=True,
            check=False,
            text=True,
            timeout=20,
        )

    def test_dual_client_artifacts_and_npm_archive(self):
        self.fixture()
        result = inspect_plugin(self.plugin, True, self.pack())
        self.assertTrue(result['success'], result)
        self.assertEqual(result['client_lanes'], ['client', 'client-v2'])
        self.assertEqual(result['archive_layout'], 'npm-package-prefix')

    def test_valid_archive_compression_formats_remain_supported(self):
        self.fixture()
        for mode in ('w', 'w:gz', 'w:bz2', 'w:xz'):
            with self.subTest(mode=mode):
                result = inspect_plugin(self.plugin, archive=self.pack(mode=mode))
                self.assertTrue(result['success'], result)
                self.assertEqual(result['archive_layout'], 'npm-package-prefix')

    def test_archive_missing_gzip_trailer_returns_structured_error(self):
        self.fixture()
        valid_archive = self.pack()
        corrupt_archive = self.root / 'missing-gzip-trailer.tgz'
        corrupt_archive.write_bytes(valid_archive.read_bytes()[:-8])

        result = inspect_plugin(self.plugin, archive=corrupt_archive)

        self.assertFalse(result['success'], result)
        self.assertIsInstance(result['errors'], list)
        self.assertTrue(result['errors'], result)

    def test_archive_with_invalid_gzip_crc_returns_structured_error(self):
        self.fixture()
        valid_archive = self.pack()
        data = bytearray(valid_archive.read_bytes())
        data[-8] ^= 0xFF
        corrupt_archive = self.root / 'invalid-gzip-crc.tgz'
        corrupt_archive.write_bytes(data)

        result = inspect_plugin(self.plugin, archive=corrupt_archive)

        self.assertFalse(result['success'], result)
        self.assertIsInstance(result['errors'], list)
        self.assertTrue(result['errors'], result)

    def test_truncated_archive_returns_json_error_and_cli_exit_one(self):
        self.fixture()
        valid_archive = self.pack()
        corrupt_archive = self.root / 'truncated.tgz'
        corrupt_archive.write_bytes(valid_archive.read_bytes()[:-32])

        result = inspect_plugin(self.plugin, archive=corrupt_archive)

        self.assertFalse(result['success'], result)
        self.assertTrue(result['errors'], result)

        completed = self.run_cli(corrupt_archive)

        self.assertEqual(completed.returncode, 1, completed.stderr)
        self.assertEqual(completed.stderr, '')
        cli_report = json.loads(completed.stdout)
        self.assertFalse(cli_report['success'], cli_report)
        self.assertIsInstance(cli_report['errors'], list)
        self.assertTrue(cli_report['errors'], cli_report)

    def test_source_only_does_not_require_a_build(self):
        self.fixture(built=False)
        self.assertTrue(inspect_plugin(self.plugin)['success'])
        self.assertFalse(inspect_plugin(self.plugin, True)['success'])

    def test_missing_v2_shim_catches_silently_skipped_client(self):
        self.fixture()
        (self.plugin / 'client-v2.js').unlink()
        result = inspect_plugin(self.plugin)
        self.assertFalse(result['success'])
        self.assertTrue(any('missing root shim client-v2.js' in e for e in result['errors']))

    def test_archive_locale_omission_is_not_masked_by_local_dist(self):
        self.fixture()
        result = inspect_plugin(self.plugin, True, self.pack(omit={'dist/locale/zh-CN.json'}))
        self.assertFalse(result['success'])
        self.assertIn('Missing or empty archive file: dist/locale/zh-CN.json', result['errors'])

    def test_archive_version_must_match_source(self):
        self.fixture()
        result = inspect_plugin(self.plugin, archive=self.pack(version='0.9.0'))
        self.assertIn('Archive manifest version differs from source manifest', result['errors'])

    def test_server_only_native_archive_does_not_require_clients(self):
        self.fixture(clients=())
        result = inspect_plugin(self.plugin, True, self.pack(prefix=''))
        self.assertTrue(result['success'], result)
        self.assertEqual(result['client_lanes'], [])
        self.assertEqual(result['archive_layout'], 'root')

    def test_archive_traversal_is_rejected_without_extraction(self):
        self.fixture()
        result = inspect_plugin(self.plugin, archive=self.pack(unsafe=True))
        self.assertFalse(result['success'])
        self.assertFalse((self.root / 'outside.txt').exists())

    def test_missing_server_artifact_fails(self):
        self.fixture()
        (self.plugin / 'dist/server/index.js').unlink()
        result = inspect_plugin(self.plugin, True)
        self.assertIn('Missing or empty artifact: dist/server/index.js', result['errors'])

    def test_manifest_entry_cannot_escape_plugin(self):
        self.fixture()
        manifest = json.loads((self.plugin / 'package.json').read_text())
        manifest['main'] = '../outside.js'
        self.write('package.json', json.dumps(manifest))
        self.assertFalse(inspect_plugin(self.plugin)['success'])

    def test_warns_on_untagged_prepend_listener_before_stop(self):
        self.fixture(built=False)
        self.write(
            'src/server/plugin.ts',
            "export class Demo extends Plugin { async load() { this.app.prependListener('beforeStop', this.stop); } }\n",
        )
        result = inspect_plugin(self.plugin)
        self.assertTrue(result['success'])
        self.assertTrue(any('_reinitializable' in w for w in result['warnings']), result['warnings'])

    def test_no_warning_when_prepend_listener_is_marked_reinitializable(self):
        self.fixture(built=False)
        self.write(
            'src/server/plugin.ts',
            "export class Demo extends Plugin { async load() { (this.stop as { _reinitializable?: boolean })._reinitializable = true; this.app.prependListener('beforeStop', this.stop); } }\n",
        )
        result = inspect_plugin(self.plugin)
        self.assertTrue(result['success'])
        self.assertFalse(any('_reinitializable' in w for w in result['warnings']), result['warnings'])

    def test_warns_on_dead_before_stop_method_without_event_subscription(self):
        self.fixture(built=False)
        self.write(
            'src/server/plugin.ts',
            'export class Demo extends Plugin { async load() {} async beforeStop() {} }\n',
        )
        result = inspect_plugin(self.plugin)
        self.assertTrue(result['success'])
        self.assertTrue(any('core PluginManager does not invoke' in w for w in result['warnings']), result['warnings'])

    def test_warns_on_cron_add_without_remove_and_weakmap_application(self):
        self.fixture(built=False)
        self.write(
            'src/server/plugin.ts',
            "const state = new WeakMap<Application, { running: boolean }>();\nexport class Demo extends Plugin { async load() { this.app.cronJobManager.addJob({ cronTime: '0 0 * * * *', onTick() {} }); } }\n",
        )
        result = inspect_plugin(self.plugin)
        self.assertTrue(result['success'])
        self.assertTrue(any('cronJobManager.removeJob()' in w for w in result['warnings']), result['warnings'])
        self.assertTrue(any('WeakMap<Application' in w for w in result['warnings']), result['warnings'])


if __name__ == '__main__':
    unittest.main()
