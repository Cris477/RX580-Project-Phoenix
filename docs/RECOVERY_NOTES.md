# Binary analysis and recovery notes

## Observed starting conditions

The working switch position contained firmware 113-P20-XTX-I1366M8G-W82, subsystem ID 1682:9580, and a reported 2150 MHz default memory clock. The other position contained firmware 113-58085SSD1-W90, subsystem ID 1682:C580, and exhibited no display output and Windows Code 43. Both ROMs were backed up. AMDVBFlash 3.15 reported ERROR 0FL01 (SSID mismatch) when an initial attempt was made to clone the working ROM.

The recovery used the working-position ROM as a base. The exact final flash command and the reason the flasher accepted the image are not documented here; do not interpret this report as a verified force-flashing procedure.

## Verified comparison

Two 262,144-byte files were directly compared: the original working-position dump and the successful GPU-Z readback.

| Zero-based byte offset | Before (hex) | After (hex) | Interpretation |
| --- | --- | --- | --- |
| 0x00021 | 25 | C7 | Legacy ROM checksum adjustment |
| 0x00253 | 95 | C5 | High byte of embedded ATOMBIOS subsystem ID |
| 0x09DCC | D8 | 40 | Memory clock field, byte 0 |
| 0x09DCD | 47 | 0D | Memory clock field, byte 1 |

The remaining 262,140 bytes are identical.

The four-byte memory clock value at offset 0x09DCC is little-endian: D8 47 03 00 becomes 40 0D 03 00. In units of 10 kHz, these values decode to 2150 MHz and 2000 MHz respectively.

The ATOMBIOS header begins at 0x0238. The subsystem ID bytes at 0x0252–0x0253 change from 80 95 to 80 C5. GPU-Z nevertheless reported 1682:9580 for the live device after recovery. Embedded firmware and runtime identifiers must not be assumed to agree. The embedded ID change may have helped address the flasher's mismatch check, but this has not been independently established.

The legacy image length is 60,416 bytes, and both source and readback have a byte sum of zero modulo 256 over this image. This checksum is not a cryptographic authenticity or hardware compatibility test.

## Candidate A versus Phoenix

Claude's initial Candidate A changed the memory clock and checksum only (three bytes). Its SHA-256 is:

`f08b971ccbb68ca0a3546058cde17cd5796eb6ad3aca0b79ec4c8c6a39cf4583`

Phoenix is the observed working readback, not that exact candidate: the subsystem ID and checksum differ from Candidate A. Its fingerprint is:

`9007c497977e35d5654c24b749f8e9977b15c2dbaad83ab616bcd9e8a501b968`

## What this result does not establish

- The original working-position backup was not verified as a factory ROM. Its timing straps were suspected of prior mining modifications.
- Phoenix preserves those existing straps; it does not restore verified factory memory timings.
- The recovered position was originally running a different firmware. Recovery cannot be attributed solely to the frequency reduction or to a single modified byte.
- The GPU-Z UEFI checkbox indicates the presence of a UEFI image, not proof of reliable pure UEFI boot.
- The patch applies only to the exact source SHA-256. It is not suitable for patching the failed-position ROM or other RX 580 variants.
- Extended testing and independent replication are pending.

## Safety and evidence

Before attempting any firmware recovery, preserve all original ROMs, identify your exact board and memory, and maintain an independent display/recovery path. The repository script performs an offline transformation and never selects a GPU or writes to a flash chip. Do not experiment on the only bootable firmware position.

The recorded evidence consists of GPU-Z screenshots, Windows Device Manager status, and a successful Steel Nomad run (score 1013, hardware average 1015). The exact full ROMs and private screenshots are retained locally by the project owner, not redistributed here.
