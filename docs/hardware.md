# Hardware and firmware map / Mapa de hardware

Scope: Guitar effects hardware, MB V09 revision B only. Addresses below are reverse-engineered observations from the v3.5.18 package, not vendor specifications.

| Address / region | Purpose |
|---|---|
| 0x80ff7e | Delay audio buffer, aligned to 0x80ff80 for Freeze |
| 0x817f00 | Boundary / Reverse state |
| 0x814800–0x815328 (exclusive) | RAM spectral analysis and synthesis image, 2856 bytes |
| 0x815328–0x815444 (exclusive) | RAM mixer, 284 bytes |
| 0xc43360–0xc43e88 (exclusive) | Flash source of spectral image |
| 0xc43e88 | Incremental copy helper, reserved 128 bytes in v3.5.18 |
| 0xc50a14 | Freeze entry, hot code reservation 1260 bytes |
| 0xc50dcc–0xc50ee8 (exclusive) | Original mixer source copied to RAM |
| 0x82f65b | Rearm flag |
| 0xc509b8 | Internal Clean tone |
| 0x80ca68 | Preset tone table, 16 bytes per slot |

The build maps virtual patch addresses to file offsets by subtracting 0xbfff00 for these regions. The v3.5.18 image is 504600 bytes. Outer CRC16 uses Python crc_hqx(payload from offset 0x100, 0xffff), stored little endian at offset 0x14. Four additional CRC checks are maintained by the existing build tooling.

Target compiler settings: ARM Thumb Cortex-M4, fpv4-sp-d16, hard float. The 24 kHz stereo processing rate and 12 kHz mono spectral rate are inferred, not measured. RAM exclusivity and executable permissions across all devices are not proven. No cycle-accurate full hardware emulator exists in this project yet.

## Architecture
Dry audio remains in the original route. Freeze temporarily uses the delay slot and its shared arena, without persistent preset changes. Capture, analysis, synthesis and playback are separated. Never assume spare zero bytes in flash are safe; inspect references, relocation, RAM ownership and CRCs first.
