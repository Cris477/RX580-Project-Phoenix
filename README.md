# Project Phoenix — XFX RX 580 VBIOS Recovery

**Status: successful boot and benchmark on one physical card; extended stability testing pending.**

Project Phoenix documents my first GPU repair: restoring a previously nonworking VBIOS position on an XFX RX 580 GTR XXX OC+ V2.2. After unsuccessful attempts to locate an exact factory ROM, I recovered the card using a minimally modified backup from its working BIOS position, with AI-assisted binary analysis (ChatGPT and Claude).

## Hardware

| Field | Value |
| --- | --- |
| Board label | XFX RX-580P8D V2.2 |
| Edition | GTR XXX OC+ 1386 MHz |
| Retail SKU | RX-580P8DFWR (suspected, not confirmed) |
| GPU | AMD Ellesmere / Polaris |
| Device ID | 1002:67DF |
| Live subsystem ID after recovery | 1682:9580 |
| Memory | 8 GB Hynix GDDR5, 256-bit |
| Source firmware | 113-P20-XTX-I1366M8G-W82 |
| BIOS version reported by GPU-Z | 015.050.002.001.000000 |
| ROM size | 262,144 bytes (256 KiB) |

## Results — December 5, 2026

- Video output restored on the recovered BIOS position.
- Windows reports that the device is working properly; Code 43 is gone.
- GPU-Z reports 8 GB Hynix GDDR5, 2304 shaders, 1366 MHz default GPU clock and 2000 MHz default memory clock.
- AMD driver 31.0.12027.9001 initialized successfully.
- 3DMark Steel Nomad completed at 10.13 FPS with a score of **1013**.

| Benchmark | Score |
| --- | ---: |
| Previous working BIOS | 1002 |
| Phoenix recovered BIOS | 1013 |
| Hardware average displayed by 3DMark | 1015 |

The benchmark score is approximately 99.8% of the displayed average. The small improvement over the prior ROM may be within normal run-to-run variation. One benchmark is not proof of long-term stability.

## What changed?

The ROM read back from the recovered card differs from its original working-position backup by exactly four bytes. The maximum memory clock was reduced from 2150 to 2000 MHz, the embedded ATOMBIOS subsystem ID was changed from 9580 to C580, and the legacy checksum was adjusted. All other bytes, including the existing timing data, were preserved.

See [binary analysis and recovery notes](docs/RECOVERY_NOTES.md) for the exact offsets, hashes and known limitations.

## Reproduce the patch

This repository publishes a small, offline Python patcher, not a full proprietary firmware image. You must supply your own backup matching the exact expected SHA-256 fingerprint. The patcher refuses every other input, including the nonworking BIOS dump.

Requires Python 3; no third-party dependencies.

```sh
python tools/patch_phoenix.py Ellesmere.rom Phoenix_v1.0.rom
```

The output is verified against the SHA-256 of the actual successful GPU-Z readback before being saved. The patcher never flashes hardware and will not overwrite an existing file.

See [SHA256SUMS.txt](SHA256SUMS.txt) for the known input and output fingerprints.

> **Warning:** This is a custom recovery firmware, not a verified factory VBIOS or a universal RX 580 fix. Flashing the wrong ROM can disable your GPU. Do not use the patch on an unmatched ROM, do not overwrite your only working BIOS position, and do not force an incompatible firmware onto a different board.

## Remaining validation

- [x] Successful display output
- [x] Driver initialization and Device Manager status
- [x] Correct default memory frequency and VRAM detection
- [x] Steel Nomad benchmark
- [ ] Extended OCCT VRAM testing on the recovered ROM
- [ ] Extended GPU stress testing and gaming
- [ ] Repeated cold boots and pure UEFI boot validation

## Community

If you own this exact board revision, please share your hardware identifiers, memory vendor, firmware part number, ROM hash, symptoms and test results in an issue. A verified factory ROM reference would still be valuable. Avoid posting serial numbers or private data.

This is an independent educational repair project, not an official AMD or XFX release. The underlying vendor firmware remains the property of its respective rights holders. No full firmware images are distributed here.
