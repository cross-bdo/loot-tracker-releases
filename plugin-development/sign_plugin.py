"""Sign a reviewed native module locally. Never include the private key in a package."""
import argparse
import hashlib
import http.client
import json
from pathlib import Path
import re

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from plugin_host import EVENTS, LIMIT, signed_message, package_header, validate_icon, verified_package, valid_repository
from plugin_key import MODULUS
import plugin_registry


def signing_key(key_path):
    path = key_path or Path.home()/'.loot-plugin-publisher'/'plugins.pem'
    key = serialization.load_pem_private_key(path.read_bytes(), password=None)
    if not isinstance(key, rsa.RSAPrivateKey) or key.key_size != 3072 or key.public_key().public_numbers().e != 65537:
        raise ValueError('Expected RSA-3072 with exponent 65537')
    return key


def signing_registry(key, registry_path):
    if key.public_key().public_numbers().n == MODULUS:
        return None  # The owner can always sign, including offline.
    raw = registry_path.read_bytes() if registry_path else plugin_registry.fetch()
    document = plugin_registry.verify(raw)
    known = plugin_registry.current()
    if document['version'] < known['version'] or (document['version'] == known['version'] and document != known):
        raise ValueError('Stale or conflicting publisher registry')
    return document


def read_icon(path):
    with path.open('rb') as f:
        raw = f.read(4097)
    if len(raw) > 4096:
        raise ValueError('Plugin icon JSON must fit in 4096 bytes')
    icon = json.loads(raw.decode('utf-8-sig'))
    if not isinstance(icon, dict) or 'iconPath' not in icon or icon.keys() - {'iconPath', 'iconColor'}:
        raise ValueError('Expected iconPath and optional iconColor in the plugin icon file')
    validate_icon(icon)
    return icon


def encode_package(name, flag, fields, body, key, registry=None):
    modulus = key.public_key().public_numbers().n
    if modulus != MODULUS and (registry is None or modulus not in plugin_registry.authorized(registry, name.split('.')[0])):
        raise ValueError('Publisher is not authorized for this plugin ID')
    header = json.dumps(fields, separators=(',', ':')).encode() + b'\n'
    if len(header) > 513:
        raise ValueError('Plugin metadata exceeds 512 bytes. Shorten the icon path or repository name.')
    if not body or len(name) + 386 + len(header) + len(body) > LIMIT:
        raise ValueError('Plugin is empty or too large')
    package_header(header, name.split('.')[0])
    data = header + body
    message = signed_message(name, flag, hashlib.sha256(data).digest())
    signature = key.sign(message, padding.PKCS1v15(), hashes.SHA256())
    return name.encode('ascii') + b'\n' + flag + signature + data


def sign(module, stream=False, version='1.0.0', repository='', storage=False, events='', key_path=None,
         icon_path=None, registry_path=None):
    if not re.fullmatch(r'[a-z][a-z0-9-]{0,47}\.(dll|so)', module.name):
        raise ValueError('Expected a lowercase plugin ID and platform suffix')
    if not valid_repository(repository, module.stem):
        raise ValueError('Use owner/repository')
    capability = b'1' if stream else b'0'
    fields = dict(version=version,repository=repository,api=1)
    if events != '':
        fields['events']=events
    if storage:
        fields['storage'] = True
    sidecar = module.with_suffix('.icon.json')
    if icon_path is not None or sidecar.exists():
        fields.update(read_icon(icon_path or sidecar))
    key = signing_key(key_path)
    registry = signing_registry(key, registry_path)
    with module.open('rb') as f:
        package = encode_package(module.name, capability, fields, f.read(LIMIT+1), key, registry)
    module.with_suffix('.ltplugin').write_bytes(package)


def repack(package, icon_path, output, version=None, key_path=None, registry_path=None):
    """Replace only the icon and optionally version. Never overwrite the original package."""
    if output.suffix != '.ltplugin':
        raise ValueError('Write the updated package to a new .ltplugin file')
    key = signing_key(key_path)
    registry = signing_registry(key, registry_path)
    with package.open('rb') as f:
        name, flag, fields, body = verified_package(f.read(LIMIT+1), signer=key.public_key().public_numbers().n,
                                                   registry=registry)
    fields.pop('iconColor', None)
    fields.update(read_icon(icon_path))
    if version is not None:
        fields['version'] = version
    data = encode_package(name, flag, fields, body, key, registry)
    with output.open('xb') as f:
        f.write(data)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('module', type=Path, help='Native .dll or .so, or a signed .ltplugin to refresh its icon')
    parser.add_argument('--storage', action='store_true')
    parser.add_argument('--events', default='', help='Comma-separated recorder categories: '
                        + ', '.join(EVENTS))
    parser.add_argument('--version', help='Numeric major.minor.patch (required for native modules)')
    parser.add_argument('--icon', type=Path, help='Icon JSON (defaults to <id>.icon.json next to a native module)')
    parser.add_argument('--output', type=Path, help='New .ltplugin path when re-signing a package')
    parser.add_argument('--repository', default='')
    parser.add_argument('--key', type=Path, help='Private PEM of a registered plugin publisher')
    parser.add_argument('--registry', type=Path, help='Use a signed publishers.json offline instead of fetching it')
    args = parser.parse_args(argv)
    try:
        if args.module.suffix == '.ltplugin':
            if not args.output or not args.icon or args.events or args.storage or args.repository:
                parser.error('For existing packages use --icon and --output, optionally --key and --version')
            repack(args.module, args.icon, args.output, args.version, args.key, args.registry)
        else:
            if not args.version or args.output:
                parser.error('For native modules supply --version and omit --output')
            sign(args.module, False, args.version, args.repository, args.storage, args.events, args.key,
                 args.icon, args.registry)
    except (OSError, ValueError, http.client.HTTPException) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
