# CubeBaby SDK roadmap

Current reference: v3.5.18. Do not change the working image merely to rename it.

1. Freeze the reference and recovery hashes. Establish stable and experimental tracks.
2. Inventory firmware regions, ABI, shared buffers, callback sizes and worst-case CPU deadlines.
3. Build a reusable DSP library with explicit memory requirements and bounded work per audio block.
4. Build a host simulator, golden audio regression fixtures, fixed-point equivalence and ARM instruction tests.
5. Develop a deterministic patch compiler, section/CRC validation and release manifest; require exact base hashes.
6. Integrate Web MIDI Studio with preset schema versioning, backups and diagnostics.
7. Experiment with harmonic tremolo, vibrato, modulated delay and more complex effects only within verified headroom.

## Non-negotiable constraints
Preserve global Freeze behavior, dry path, 12 presets, tuner and navigation. No spillover or smart volume unless a future project decision explicitly changes scope. Do not trade sound or response time for unmeasured performance claims. SDK, full emulator and v3.6.0 stable release are planned, not delivered.
