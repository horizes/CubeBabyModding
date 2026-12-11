# v3.5.18 — Research milestone

Target: MB V09 revision B. This document is release notes, not a published GitHub Release or firmware installer.

- Global spectral Freeze usable with no active preset.
- Fixed-point synthesis with cached periodic waveform.
- Incremental preparation and RAM execution of spectral and mixer routines.
- Preserved twelve presets, navigation and tuner; no spillover.
- Original development artifact marked experimental; subsequently accepted by the project owner as the functional baseline.

Public update: [incremental Python patcher](../tools/patch_v3518.py). Exact custom v3.5.17 input required. See [download and recovery instructions](downloads.md) for hashes. Complete factory and modified firmware images are not hosted.

See [validation](validation.md) for archived test evidence and limits. Full hardware emulation and cycle measurements are not yet available. No general compatibility beyond the development unit is claimed.
