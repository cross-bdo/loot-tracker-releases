"""Read and validate plugin package metadata and signatures."""
import hashlib
import json
import re

from plugin_key import MODULUS
import plugin_registry

LIMIT = 64*1024*1024
REQUEST_STORAGE = 1
EVENTS = {'entities':2, 'movement':4, 'skills':8, 'names':16, 'equipment':32, 'knowledge':128}


def event_mask(events):
    if not isinstance(events,str):raise ValueError('Expected recorder categories')
    if not events:return 0
    names=events.split(',')
    if (len(set(names))!=len(names) or not set(names)<=EVENTS.keys()):
        raise ValueError('Unknown or conflicting recorder categories')
    return sum(EVENTS[name] for name in names)


def signed_message(filename, stream, digest):
    return b'loot-tracker-plugin-v1\n' + filename.encode('ascii') + b'\n' + stream + digest


def genuine(filename, flag, signature, data, *, signer=None, registry=None):
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import padding, rsa

    match = re.fullmatch(r'([a-z][a-z0-9-]{0,47})\.(dll|so)', filename)
    if not match or len(signature) != 384:
        return False
    message = signed_message(filename, flag, hashlib.sha256(data).digest())
    def candidates():
        yield MODULUS
        if signer == MODULUS:
            return
        try:
            document = plugin_registry.current() if registry is None else registry
        except ValueError:
            return  # Owner-only while no reliable delegated authority exists.
        yield from plugin_registry.authorized(document, match[1])[1:]
    for modulus in candidates():
        if signer is not None and signer != modulus:
            continue
        try:
            rsa.RSAPublicNumbers(65537, modulus).public_key().verify(
                signature, message, padding.PKCS1v15(), hashes.SHA256())
            return True
        except InvalidSignature:
            continue
    return False


def valid_repository(repository, plugin_id):
    return isinstance(repository, str) and (
        re.fullmatch(r'(?:[A-Za-z0-9-]+/[A-Za-z0-9_.-]+)?', repository) is not None)


def validate_icon(fields):
    """Keep the signed 22×22 stroke grammar in sync with dashboard-qt/src/pluginicon.h."""
    if 'iconPath' not in fields and 'iconColor' not in fields:
        return
    if fields.get('iconColor', 'accent') not in ('red', 'green', 'cyan', 'yellow', 'purple', 'blue', 'accent'):
        raise ValueError('Invalid plugin icon color')
    path = fields.get('iconPath')
    coordinate = r'(?:(?:[0-9]|1[0-9]|2[01])(?:\.[0-9])?|22(?:\.0)?)'
    point = f'{coordinate} +{coordinate}'
    segment = f'(?:[HV] *{coordinate}|L *{point}|Q *{point} +{point}|C *{point} +{point} +{point})'
    subpath = f'M *{point}(?: *{segment})+(?: *Z)?'
    if not isinstance(path, str) or len(path) > 320 or not re.fullmatch(f'{subpath}(?: *{subpath})*', path):
        raise ValueError('Expected a 22×22 stroke path of up to 320 ASCII characters')


def package_header(header, plugin_id):
    fields = json.loads(header.decode('utf-8'))
    if (not isinstance(fields, dict) or type(fields.get('api')) is not int or fields['api'] != 1
            or not header.endswith(b'\n') or len(header) > 513
            or not isinstance(fields.get('version'), str)
            or not re.fullmatch(r'[0-9]{1,6}(\.[0-9]{1,6}){2}', fields['version'])
            or ('events' in fields and not fields['events'])
            or not valid_repository(fields.get('repository', ''), plugin_id)):
        raise ValueError('Invalid plugin metadata')
    validate_icon(fields)
    mask = event_mask(fields.get('events', ''))
    if fields.get('storage') is True:
        mask |= REQUEST_STORAGE
    return fields, mask


def verified_package(data, *, signer=None, registry=None):
    """Read either platform's package for publishing or same-publisher repackaging."""
    boundary = data.find(b'\n', 0, 53)
    if len(data) > LIMIT or boundary < 1:
        raise ValueError('Invalid package size or module name')
    name = data[:boundary].decode('ascii')
    match = re.fullmatch(r'([a-z][a-z0-9-]{0,47})\.(dll|so)', name)
    flag = data[boundary + 1:boundary + 2]
    offset = boundary + 386
    end = data.find(b'\n', offset, offset + 513)
    if (not match or flag not in (b'0', b'1') or end < 0 or end + 1 >= len(data)
            or not genuine(name, flag, data[boundary + 2:offset], memoryview(data)[offset:],
                           signer=signer, registry=registry)):
        raise ValueError('Invalid package or mismatched plugin signer')
    fields, _ = package_header(data[offset:end + 1], match[1])
    return name, flag, fields, memoryview(data)[end + 1:]
