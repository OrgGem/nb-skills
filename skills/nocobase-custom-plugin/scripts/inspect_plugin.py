#!/usr/bin/env python3
"""Read-only structural checks for standard NocoBase 2.x plugin source/artifacts."""

import argparse
import json
import re
import sys
import tarfile
from pathlib import Path, PurePosixPath, PureWindowsPath

ARCHIVE_ERRORS = (OSError, EOFError, ValueError, tarfile.TarError)
try:
    from compression.zstd import ZstdError

    ARCHIVE_ERRORS += (ZstdError,)
except ImportError:
    pass
try:
    from lzma import LZMAError

    ARCHIVE_ERRORS += (LZMAError,)
except ImportError:
    pass
try:
    from zlib import error as ZlibError

    ARCHIVE_ERRORS += (ZlibError,)
except ImportError:
    pass


PREPEND_BEFORE_STOP_RE = re.compile(r"\.prependListener(?:\?\.)?\s*\(\s*['\"]beforeStop['\"]")
EVENT_BEFORE_STOP_RE = re.compile(
    r"(?:\.(?:on|prependListener)(?:\?\.)?\s*\(|onReinitializable\([^,]+,\s*)['\"]beforeStop['\"]"
)
DEAD_LIFECYCLE_METHOD_RE = re.compile(r"\basync\s+(beforeStop|beforeUnload|beforeDestroy)\s*\(")
EXTENDS_PLUGIN_RE = re.compile(r"\bclass\s+\w+\s+extends\s+Plugin\b")
WEAKMAP_APP_RE = re.compile(r"\bnew\s+WeakMap\s*<\s*Application\b")


def inspect_server_lifecycle(plugin: Path, server: Path, warnings: list[str]) -> None:
    if not server.is_dir():
        return
    cron_add_files: list[str] = []
    has_cron_remove = False
    for path in sorted(server.rglob('*')):
        if not path.is_file() or path.suffix not in ('.ts', '.tsx', '.js'):
            continue
        rel_parts = path.relative_to(server).parts
        if '__tests__' in rel_parts or re.search(r'\.(?:test|spec)\.[^.]+$', path.name):
            continue
        try:
            text = path.read_text(encoding='utf-8-sig')
        except OSError:
            continue
        rel = path.relative_to(plugin).as_posix()
        if PREPEND_BEFORE_STOP_RE.search(text) and '_reinitializable' not in text:
            warnings.append(
                f"{rel}: prependListener('beforeStop', ...) without _reinitializable = true leaks across app.reload()/restart()"
            )
        if EXTENDS_PLUGIN_RE.search(text) and DEAD_LIFECYCLE_METHOD_RE.search(text) and not EVENT_BEFORE_STOP_RE.search(text):
            warnings.append(
                f"{rel}: Plugin defines beforeStop/beforeUnload/beforeDestroy method(s) without subscribing to app 'beforeStop' event (core PluginManager does not invoke these methods)"
            )
        if 'cronJobManager.addJob(' in text or 'cronJobManager?.addJob(' in text:
            cron_add_files.append(rel)
        if 'cronJobManager.removeJob(' in text or 'cronJobManager?.removeJob(' in text:
            has_cron_remove = True
        if WEAKMAP_APP_RE.search(text):
            warnings.append(
                f"{rel}: WeakMap<Application, ...> splits state between plugin this.app (Proxy) and ctx.app (raw Application); use Symbol.for(...) on app instead"
            )
    if cron_add_files and not has_cron_remove:
        warnings.append(
            f"{cron_add_files[0]}: cronJobManager.addJob() used without cronJobManager.removeJob() in src/server; cron jobs leak across app.restart()/reload()"
        )


def relative_path(value: str) -> str:
    normalized = value.replace(chr(92), '/')
    path = PurePosixPath(normalized)
    if path.is_absolute() or PureWindowsPath(value).drive or '..' in path.parts:
        raise ValueError(f'Expected a safe relative path: {value}')
    return path.as_posix()


def inspect_plugin(plugin: Path, artifacts: bool = False, archive: Path | None = None) -> dict:
    plugin = plugin.resolve()
    errors: list[str] = []
    warnings: list[str] = []
    required = {'package.json'}
    lanes: list[str] = []
    report = {
        'plugin': str(plugin),
        'errors': errors,
        'warnings': warnings,
        'client_lanes': lanes,
        'limits': 'Structure only: no build freshness, semantic typecheck, dependency resolution or runtime proof.',
    }

    def finish() -> dict:
        report['required_artifact_paths'] = sorted(required)
        report['success'] = not errors
        return report

    try:
        manifest = json.loads((plugin / 'package.json').read_text(encoding='utf-8-sig'))
        if not isinstance(manifest, dict):
            raise ValueError('Expected an object')
    except (OSError, ValueError) as exc:
        errors.append(f'Cannot read plugin package.json: {exc}')
        return finish()

    report['name'] = manifest.get('name')
    report['version'] = manifest.get('version')
    for key in ('name', 'version', 'main'):
        if not isinstance(manifest.get(key), str) or not manifest[key].strip():
            errors.append(f'Manifest requires a nonempty {key} for this standard layout')
    if not isinstance(manifest.get('files'), list):
        warnings.append('No files allowlist; inspect npm packing rules and actual archive contents')
    if not isinstance(manifest.get('nocobase'), dict):
        warnings.append('No nocobase metadata object; check host compatibility and edition metadata')

    main = manifest.get('main')
    if isinstance(main, str) and main.strip():
        try:
            required.add(relative_path(main))
        except ValueError as exc:
            errors.append(str(exc))

    for lane in ('client', 'client-v2'):
        source = plugin / 'src' / lane
        shim = plugin / f'{lane}.js'
        if not source.exists() and not shim.exists():
            continue
        lanes.append(lane)
        if not shim.is_file():
            errors.append(f'{lane}: missing root shim {lane}.js; standard builder skips this client')
        if not any((source / f'index{ext}').is_file() for ext in ('.ts', '.tsx', '.js', '.jsx')):
            errors.append(f'{lane}: missing src/{lane}/index source entry')
        required.update((f'{lane}.js', f'dist/{lane}/index.js'))

    server = plugin / 'src' / 'server'
    if server.exists() and not any((server / f'index{ext}').is_file() for ext in ('.ts', '.tsx', '.js', '.jsx')):
        errors.append('Missing src/server/index source entry')
    inspect_server_lifecycle(plugin, server, warnings)
    if (plugin / 'server.js').exists():
        required.update(('server.js', 'dist/server/index.js'))

    locales = sorted((plugin / 'src' / 'locale').glob('*.json'))
    for locale in locales:
        required.add(f'dist/locale/{locale.name}')
        try:
            json.loads(locale.read_text(encoding='utf-8-sig'))
        except (OSError, ValueError):
            errors.append(f'Invalid source locale JSON: src/locale/{locale.name}')
    if locales:
        missing = {'en-US.json', 'zh-CN.json'} - {p.name for p in locales}
        if missing:
            warnings.append('Check required locale coverage: ' + ', '.join(sorted(missing)))
    required.add('dist/externalVersion.js')

    if artifacts:
        for name in sorted(required):
            target = plugin / name
            if not target.is_file() or target.stat().st_size == 0:
                errors.append(f'Missing or empty artifact: {name}')
        for lane in ('client', 'client-v2', 'server'):
            if (plugin / f'{lane}.d.ts').is_file() and not (plugin / 'dist' / lane / 'index.d.ts').is_file():
                warnings.append(f'{lane}.d.ts exists without standard generated index.d.ts; inspect declaration targets')

    if archive is not None:
        report['archive'] = str(archive.resolve())
        try:
            with tarfile.open(archive, 'r:*') as tar:
                members: dict[str, tarfile.TarInfo] = {}
                for member in tar:
                    name = relative_path(member.name)
                    if member.issym() or member.islnk():
                        errors.append(f'Archive contains a link; inspect explicitly: {name}')
                    elif member.isfile():
                        if name in members:
                            errors.append(f'Duplicate archive member: {name}')
                        members[name] = member
                prefix = 'package/' if 'package/package.json' in members else ''
                report['archive_layout'] = 'npm-package-prefix' if prefix else 'root'
                for name in sorted(required):
                    member = members.get(prefix + name)
                    if member is None or member.size == 0:
                        errors.append(f'Missing or empty archive file: {name}')
                package_member = members.get(prefix + 'package.json')
                if package_member is not None:
                    if package_member.size > 1024 * 1024:
                        raise ValueError('Archive package.json is unexpectedly large')
                    stream = tar.extractfile(package_member)
                    if stream is None:
                        raise ValueError('Cannot read archive package.json')
                    with stream:
                        packaged = json.loads(stream.read().decode('utf-8-sig'))
                    if not isinstance(packaged, dict):
                        raise ValueError('Archive package.json must be an object')
                    for key in ('name', 'version', 'main'):
                        if packaged.get(key) != manifest.get(key):
                            errors.append(f'Archive manifest {key} differs from source manifest')
                # Tar iteration can stop at the end marker before the compression footer is verified.
                while tar.fileobj.read(1024 * 1024):
                    pass
        except ARCHIVE_ERRORS as exc:
            errors.append(f'Cannot validate archive: {exc}')

    return finish()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plugin', required=True, type=Path, help='Standard plugin source directory')
    parser.add_argument('--artifacts', action='store_true', help='Check current dist output without executing it')
    parser.add_argument('--archive', type=Path, help='Inspect a real archive without extracting it')
    args = parser.parse_args()
    report = inspect_plugin(args.plugin, args.artifacts, args.archive)
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 0 if report['success'] else 1


if __name__ == '__main__':
    sys.exit(main())
