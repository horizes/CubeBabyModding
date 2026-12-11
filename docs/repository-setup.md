# Repository configuration / Configuração do repositório

Maintainer checklist. The public identity in the README is Embedded Tone Lab (provisional name, subject to clearance). The GitHub repository slug remains the legacy name until the maintainer renames it in Settings.

## Recommended metadata

- Repository name: EmbeddedToneLab
- Visibility: Public
- Description: Independent embedded audio DSP and programmable guitar effects research
- Topics: dsp, embedded-audio, guitar-effects, firmware, reverse-engineering, arm, cortex-m4, spectral-freeze, shoegaze, web-midi, audio-processing, fixed-point, guitar-pedal
- Default branch: main
- Enable Issues for reproducible bug reports and research proposals.
- Keep the existing version history. Do not force-push to remove earlier terminology.
- Keep complete firmware images out of releases, commits and attachments.
- Do not attach a blanket license until ownership and third-party provenance are verified. MIT is the proposed license for independently authored, cleared components only.
- Publish the editor through Pages only after source review and Web MIDI compatibility checks. No live editor URL is claimed yet.

## Release checklist

Record the exact compatible board, base and target SHA-256, changed regions, memory usage, tests, known limitations, recovery and provenance. Distinguish a user-tested milestone from a universally validated stable release. The incremental patch is not a factory-to-custom installer. See downloads.md and validation.md.

## Community

Use the issue forms and pull request template supplied in this repository. Do not use issues to exchange proprietary firmware. Report unauthorized material privately to the maintainer through the available contact channels.
