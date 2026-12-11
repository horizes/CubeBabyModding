# Embedded Tone Lab SDK roadmap

Current reference: v3.5.18. Do not change the working image merely to rename it.

1. Freeze reference and recovery hashes. Establish stable and experimental tracks.
2. Inventory firmware regions, ABI, shared buffers, callback sizes and worst-case CPU deadlines.
3. Build a reusable DSP library with explicit memory requirements and bounded work per audio block.
4. Build a host simulator, golden audio regression fixtures, fixed-point equivalence and ARM instruction tests.
5. Develop a deterministic patch compiler, section/CRC validation and release manifest; require exact base hashes.
6. Integrate an independent Web MIDI editor with preset schema versioning, backups and diagnostics.
7. Experiment with additional effects only within verified headroom.

Preserve global Freeze behavior, dry path, twelve presets, tuner and navigation. No spillover or smart volume unless explicitly reconsidered. SDK, full emulator and v3.6.0 stable release are planned, not delivered.
