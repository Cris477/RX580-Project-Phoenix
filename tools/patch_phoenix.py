#!/usr/bin/env python3
"""Reproduce the exact observed Phoenix v1.0 ROM from its matching backup.

Offline file transformation only. Never flashes a GPU.
"""
import argparse
import hashlib
from pathlib import Path

SIZE = 262144
SOURCE_SHA256 = "b921b739ab2b7a082b93bfa85d585d7c547177ccf0aa451ac52d694b7a0ccae8"
PHOENIX_SHA256 = "9007c497977e35d5654c24b749f8e9977b15c2dbaad83ab616bcd9e8a501b968"
CHANGES = (
    (0x00021, 0x25, 0xC7),
    (0x00253, 0x95, 0xC5),
    (0x09DCC, 0xD8, 0x40),
    (0x09DCD, 0x47, 0x0D),
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def legacy_checksum_valid(data):
    if len(data) != SIZE or data[:2] != b"\x55\xaa":
        return False
    legacy_size = data[2] * 512
    return legacy_size == 60416 and sum(data[:legacy_size]) % 256 == 0


def patch_rom(source):
    if len(source) != SIZE or digest(source) != SOURCE_SHA256:
        raise ValueError("Input does not match the exact supported source ROM; refusing to patch.")
    if not legacy_checksum_valid(source):
        raise ValueError("Source legacy checksum is invalid.")
    result = bytearray(source)
    for offset, before, after in CHANGES:
        if result[offset] != before:
            raise ValueError(f"Unexpected original byte at 0x{offset:05X}.")
        result[offset] = after
    if not legacy_checksum_valid(result):
        raise ValueError("Patched legacy checksum is invalid.")
    if digest(result) != PHOENIX_SHA256:
        raise ValueError("Output differs from the known successful readback.")
    return bytes(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Exact matching source ROM backup")
    parser.add_argument("output", type=Path, help="New output ROM path; must not exist")
    args = parser.parse_args()
    try:
        result = patch_rom(args.source.read_bytes())
        with args.output.open("xb") as stream:
            stream.write(result)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")
    print(f"Created: {args.output}")
    print(f"SHA-256: {digest(result)}")
    print("Matches the tested readback. Hardware compatibility is not guaranteed.")


if __name__ == "__main__":
    main()
