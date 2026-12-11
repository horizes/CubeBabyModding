# CubeBaby Modding — Custom firmware & DSP research

**Cuvave / M-VAVE Cube Baby Guitar · MB V09 · revision B only**

Independent reverse-engineering and guitar DSP research: custom effects, spectral freeze, firmware patching, Web MIDI preset editing and an eventual modular SDK.

[Português](#português) · [Hardware and firmware map](docs/hardware.md) · [Modification guide](docs/modding.md) · [Development history](CHANGELOG.md) · [SDK roadmap](docs/sdk.md) · [Validation](docs/validation.md)

## Get started / Comece aqui

- [Official firmware sources and compatibility guide](docs/downloads.md)
- [Incremental patcher v3.5.17 → v3.5.18](tools/patch_v3518.py) (Python 3, exact intermediate custom base required)
- [Patch source (ARM Assembly + linker script)](src/v3.5.18/)
- [Shoegaze 12-preset collection](presets/CubeBaby_v3.4.0_Shoegaze_12presets.json)
- [Patcher unit tests](tests/test_patch_v3518.py)

Download the repository using Code → Download ZIP. Run `python -m unittest discover -s tests` from the extracted repository root. The full Studio and complete stock-to-custom build pipeline are not yet published in this repository. Do not flash the patcher output unless compatibility and recovery are confirmed.

## Current milestone: v3.5.18

A user-tested milestone, designated as the baseline for future development. The distributed development package called this build experimental; it is not a generally certified stable release. Do not flash other hardware revisions.

- Global spectral freeze: hold B to arm; wait for a valid note/chord, sustain indefinitely and play over it; hold B again to stop.
- B LED feedback: two flashes on activation, one on deactivation.
- Tape and reverse delay, Ethereal reverb, dynamic crush/bitcrusher, tremolo, preset navigation and tuner.
- 12 shoegaze-oriented presets; Clean-mode global Freeze route.
- Incremental FFT, fixed-point oscillator synthesis, loop closure and RAM execution experiments.
- No spillover: deliberately removed to preserve DSP headroom.

**Important:** This is documentation and research, not a universal firmware download. Modified or original vendor firmware images are not redistributed here while their licensing is unverified. Use only firmware you are entitled to use, identify revision B, back up presets and establish a recovery procedure before flashing. Wrong images can render a device unusable.

## Português

Projeto independente de engenharia reversa e modificações da pedaleira Cuvave/M-VAVE Cube Baby Guitar. A base atual é a v3.5.18, aprovada pelo proprietário da unidade de desenvolvimento. O objetivo é transformar os experimentos em uma plataforma de DSP modular, com testes reproduzíveis, mapeamento de memória e editor de presets.

O Freeze global é acionado segurando B: aguarda sinal, captura automaticamente, sustenta uma textura espectral indefinidamente e permite tocar por cima. O mesmo comando desliga o efeito.

**Compatibilidade:** somente MB V09 revisão B; não confundir com revisão A, AC, Bass ou outras variantes. O projeto não é afiliado ao fabricante. Não grave firmware sem recuperação confirmada.

## Discoverability

Search terms: Cuvave Cube Baby custom firmware, M-VAVE Cube Baby Guitar firmware mod, CubeBaby Modding, MB V09 revision B, ARM Cortex-M4 DSP, spectral freeze pedal, shoegaze guitar effects, Web MIDI preset editor, firmware reverse engineering.

## Contributing

Please report exact board/firmware revision, preset, reproduction steps, expected/actual behavior and recovery status. Do not upload proprietary firmware dumps or personal information to issues. See [CONTRIBUTING.md](CONTRIBUTING.md). The source licensing decision is pending; public visibility alone does not grant a reuse license.
