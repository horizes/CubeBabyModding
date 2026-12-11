# Embedded Tone Lab

**Independent research in embedded audio DSP and programmable guitar effects**

[Português](#português) · [Hardware research](docs/hardware.md) · [Modification guide](docs/modding.md) · [Obtaining compatible firmware](docs/downloads.md) · [Development history](CHANGELOG.md) · [SDK roadmap](docs/sdk.md) · [Validation](docs/validation.md)

## Get started

The current research target is a guitar effects device with board identifier **MB V09, revision B only**. No compatibility with other revisions or models is claimed.

- [Firmware acquisition and recovery guide](docs/downloads.md)
- [Incremental patch v3.5.17 → v3.5.18](tools/patch_v3518.py) (Python 3; requires exact intermediate custom input)
- [ARM assembly and linker script](src/v3.5.18/)
- [12 shoegaze presets](presets/)
- [Patcher tests](tests/)
- [Publication policy and third-party notices](NOTICE.md)
- [v3.5.18 research milestone notes](docs/release-v3.5.18.md)
- [Community and repository setup](docs/repository-setup.md)
- [Contribute a bug report, experiment or patch](CONTRIBUTING.md)

Download the repository using Code → Download ZIP. Run `python -m unittest discover -s tests` from the extracted repository root. The full editor, SDK and stock-to-custom patch chain are not yet published.

## Current research milestone: v3.5.18

User-tested on the development unit; not a universally validated release. The research includes global spectral freeze, tape and reverse delay, Ethereal reverb, dynamic crush, tremolo, twelve presets and tuner integration. Hold B to arm Freeze; it waits for a valid note/chord, sustains indefinitely and allows dry playing over it. Hold B again to stop. Two LED flashes indicate arming and one indicates stopping. Spillover was intentionally removed.

Research topics: incremental FFT, fixed-point oscillator synthesis, ARM Cortex-M4 assembly, bounded real-time audio processing, shared memory, RAM execution, Web MIDI, spectral synthesis and shoegaze effects.

## Português

Projeto independente de pesquisa em processamento digital de áudio embarcado e efeitos programáveis para guitarra. A referência atual é a v3.5.18, testada na unidade de desenvolvimento. A compatibilidade é limitada à placa MB V09 revisão B.

O Freeze global é acionado segurando B, aguarda áudio válido e sustenta uma textura espectral indefinidamente, permitindo tocar por cima. O mesmo comando desliga o efeito. A meta é um SDK modular, com testes reproduzíveis, mapeamento de memória e editor de presets.

Consulte o [guia de obtenção e recuperação](docs/downloads.md) antes de qualquer modificação. O patch exige a versão intermediária customizada exata e não funciona diretamente com firmware de fábrica.

## Independence and safety

This is an unofficial research project, not affiliated with, endorsed by or sponsored by any hardware manufacturer. No complete proprietary firmware images are hosted by this project. Obtain compatible firmware through legitimate sources. Back up presets and establish recovery before modifying a device. Incorrect firmware can render hardware unusable.

Public visibility does not establish a license. See [NOTICE.md](NOTICE.md) and [CONTRIBUTING.md](CONTRIBUTING.md). The proposed independent project name is provisional, not a registered mark or a claim of clearance.
