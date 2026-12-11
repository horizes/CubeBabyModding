# Validation and limitations

Archived v3.5.18 package results (not newly executed during repository publication):

- 16 adapter cases, 6400 playback blocks.
- 1,646,280 scalar output samples and 131,072 table samples compared against v3.5.17; zero differences reported.
- 198 mixer comparisons exact.
- Preparation frames: 9083–11308 in both versions in the reported test cases.
- Five CRC checks passed; 126 changed bytes including outer CRC.
- RAM mixer: 284 additional reserved bytes; 71 extra copy words; no new preparation stage.

The package recorded physical_test=false, full_arm_emulation=false and cycles_measured=false when generated. The project owner subsequently reported completion of development. That is not independent validation across devices. Execution permissions and ownership of the extended delay arena are not established universally.

## Regression checklist
Check Clean with no preset, A1/A4 Ethereal, B2/C3 without Ethereal, all 12 presets, B-long toggling and LED, short and sustained notes, chords, repeated rearm, dry audio, tuner and bank navigation. Observe any crackle during capture, first synthesis period or steady state. An approximately 0.683-second recurring artifact may relate to the table seam, but causality requires measurement.
