# Firmware modification guide / Guia de modificações

## Safety and reproducibility
1. Identify the exact Guitar MB V09 revision B. Revision A is not interchangeable.
2. Save presets and obtain the correct recovery firmware through a legitimate source. Confirm recovery procedure before experimenting.
3. Hash the input firmware. Reject unexpected hashes, lengths or original bytes.
4. Compile small freestanding ARM Thumb payloads with clang and link at verified addresses using lld. Inspect disassembly and section sizes.
5. Patch only explicit whitelisted regions. Recalculate outer CRC; verify all five checks.
6. Compare output against the original, record SHA-256, changed offsets, memory limits and test results.
7. Run native ASan/UBSan tests, then instruction-level checks where available. Test on hardware at low output volume; verify Clean, presets, tuner, navigation, LEDs and rearming. Native tests cannot prove realtime deadlines.
8. Keep a recovery release and roll back if any function regresses.

## Freeze implementation
The detector waits indefinitely for qualified input. Two low-pass stages precede capture, with a short wait after the detector threshold to avoid the attack. Capture is 1024 mono samples; analysis uses a 2048-point real FFT. Twelve spectral components drive fixed-point oscillators; the first period is cached in an 8192-sample table. The steady-state loop uses interpolation and wet/dry mixing. Wet gain was increased by 3 dB. No spillover.

A long B press toggles the global effect; LED B flashes twice on enable and once on disable. New notes remain audible over the sustain. The v3.5.17 routing change allows Clean without an active preset.

## v3.5.18 incremental patch
Requires exact base v3.5.17 SHA-256:
`8eb1711459121af7542bb26086a75000124540fe54736c2e01d5dc827c06a309`.
Patch helper at 0xc43e88, branch at 0xc50ce0, copy count at 0xc50db4 (714 to 785 float). Copy the existing 284-byte mixer to 0x815328, one word per frame during capture. Preserve existing spectral and mixer source bytes. Recompute outer CRC. Expected output SHA-256:
`928d13cb1961c04006809ab06f6af8cf114f7234b255e95f53148c662fe2a103`.

This is an incremental patch, not a stock-to-custom installer. The exact intermediate base is necessary. Vendor images are not distributed here; a clean stock-to-custom patch pipeline remains a roadmap item.
