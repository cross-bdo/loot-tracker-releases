"""Verify the same canonical signed snapshot as the Qt plugin manager."""
import base64
import json
from pathlib import Path
import re
import threading

from app_paths import DATA
from plugin_key import MODULUS

URL = 'https://raw.githubusercontent.com/cross-bdo/loot-tracker-releases/main/publishers.json'
BOOTSTRAP = Path(__file__).with_name('publishers.json')
LIMIT = 131072
DOMAIN = b'loot-tracker-publishers-v1\n'
ID = re.compile('[a-z][a-z0-9-]{0,47}')
NAMESPACE = re.compile(r'[a-z][a-z0-9-]{0,45}-\*')
_lock = threading.Lock()
_seen = {}


def _encode(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':')).encode('ascii')


def _validate(document):
    if (not isinstance(document, dict) or document.keys() != {'publishers', 'version'}
            or type(document['version']) is not int or not 1 <= document['version'] <= 2147483647
            or not isinstance(document['publishers'], dict)):
        raise ValueError('Invalid registry version or structure')
    keys = {MODULUS}
    exact, prefixes = set(), set()
    for name, row in document['publishers'].items():
        if (not isinstance(name, str) or not ID.fullmatch(name) or not isinstance(row, dict)
                or row.keys() != {'modulus', 'scopes'} or not isinstance(row['modulus'], str)
                or not re.fullmatch('[89a-f][0-9a-f]{766}[13579bdf]', row['modulus'])):
            raise ValueError('Invalid publisher or key')
        n = int(row['modulus'], 16)
        if n in keys:
            raise ValueError('Duplicate publisher key')
        keys.add(n)
        scopes = row['scopes']
        if (not isinstance(scopes, list) or not scopes or any(not isinstance(s, str) for s in scopes)
                or sorted(set(scopes)) != scopes):
            raise ValueError('Expected nonempty sorted unique scopes')
        if scopes == ['*']:
            continue  # Explicit unrestricted publisher, separate from scoped grants.
        for s in scopes:
            if ID.fullmatch(s) and s not in exact:
                exact.add(s)
            elif NAMESPACE.fullmatch(s) and s[:-1] not in prefixes:
                prefixes.add(s[:-1])
            else:
                raise ValueError('Duplicate or invalid plugin scope')
    # A namespace requires a nonempty suffix. "john-" itself is a distinct ID.
    for s in exact | prefixes:
        if any(s[:i] in prefixes for i in range(2, len(s))):
            raise ValueError('Overlapping publisher scopes')


def _wire(payload, signature):
    return _encode(dict(payload=base64.b64encode(payload).decode('ascii'),
                        signature=base64.b64encode(signature).decode('ascii'))) + b'\n'


def verify(raw):
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import padding, rsa
    if not isinstance(raw, bytes) or len(raw) > LIMIT:
        raise ValueError('Invalid registry size')
    try:
        envelope = json.loads(raw.decode('ascii'))
        payload, signature = (base64.b64decode(envelope[k], validate=True) for k in ('payload', 'signature'))
        if len(signature) != 384 or _wire(payload, signature) != raw:
            raise ValueError('Noncanonical publisher registry')
        rsa.RSAPublicNumbers(65537, MODULUS).public_key().verify(
            signature, DOMAIN + payload, padding.PKCS1v15(), hashes.SHA256())
        document = json.loads(payload.decode('ascii'))
        _validate(document)
        if _encode(document) != payload:
            raise ValueError('Noncanonical registry payload')
        return document
    except (InvalidSignature, TypeError, KeyError, RecursionError) as exc:
        raise ValueError('Invalid publisher registry') from exc


def authorized(document, plugin_id):
    if not ID.fullmatch(plugin_id):
        return ()
    keys = [MODULUS]
    for row in document['publishers'].values():
        for scope in row['scopes']:
            if scope in ('*', plugin_id) or (scope.endswith('-*') and plugin_id.startswith(scope[:-1])
                                      and len(plugin_id) >= len(scope)):
                keys.append(int(row['modulus'], 16))
                break
    return tuple(keys)


def _read(path):
    with path.open('rb') as f:
        return verify(f.read(LIMIT+1))


def current(*, recovering=False):
    """Read both snapshots without regressing on replacement or a torn pair."""
    with _lock:
        try:
            bootstrap = _read(BOOTSTRAP)
        except OSError as exc:
            raise ValueError('Missing signed publisher bootstrap') from exc
        choices = [bootstrap]
        damaged = False
        for name in ('publishers.json', 'publishers.backup.json'):
            try:
                choices.append(_read(DATA/name))
            except FileNotFoundError:
                continue
            except (OSError, ValueError):
                damaged = True
        if damaged and len(choices) == 1 and not recovering:
            raise ValueError('No verified publisher cache remains')
        previous = _seen.get(DATA)
        disk_version = max(d['version'] for d in choices)
        if previous:
            choices.append(previous)
        best = max(choices, key=lambda d: d['version'])
        if not recovering and best['version'] > disk_version:
            raise ValueError('New publisher registry not persisted')
        if any(d['version'] == best['version'] and d != best for d in choices):
            if recovering:
                return dict(version=best['version'], publishers=None)
            raise ValueError('Conflicting publisher registry snapshots')
        _seen[DATA] = best
        return best


def fetch():
    """Download the signed publisher list over HTTPS."""
    import http.client
    from urllib.parse import urlsplit
    url = urlsplit(URL)
    connection = http.client.HTTPSConnection(url.hostname, timeout=10)
    try:
        connection.request('GET', url.path, headers={'Cache-Control': 'no-cache'})
        with connection.getresponse() as response:
            if response.status != 200:
                raise ValueError(f'Publisher registry HTTP {response.status}')
            raw = response.read(LIMIT+1)
            verify(raw)
            return raw
    finally:
        connection.close()
