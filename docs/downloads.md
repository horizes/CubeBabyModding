# Obtaining compatible firmware / Como obter o firmware

**Target: Guitar MB V09 revision B only. Read before modifying a device.**

## Finding factory firmware online

Check the exact device identification printed on your unit, original packaging, manual or purchase documentation. Use that model to locate the manufacturer's official support/download center on the internet. Search using the exact model together with the terms "official firmware download", "firmware recovery" and "MB V09 revision B". Prefer the official domain over unverified mirrors; if the historical image is unavailable, contact the manufacturer's support for the correct recovery image and updater.

Confirm the board revision, file provenance, model and recovery instructions. Do not substitute images for revision A or other instruments or hardware variants. A filename alone is not evidence of compatibility. We have not confirmed an available factory image for this exact board revision. No external download is endorsed by this project.

## Incremental update v3.5.17 → v3.5.18

Use the exact intermediate custom v3.5.17 image from your own legitimate project backup. It is not a factory image and is not hosted here. The full stock-to-custom patch chain remains unpublished.

Install Python 3 and download [patch_v3518.py](../tools/patch_v3518.py):

    python patch_v3518.py input_v3517.up output_v3518.up

Input SHA-256:

    8eb1711459121af7542bb26086a75000124540fe54736c2e01d5dc827c06a309

Expected output SHA-256:

    928d13cb1961c04006809ab06f6af8cf114f7234b255e95f53148c662fe2a103

The patcher checks the exact input hash, size and five CRCs, refuses wrong inputs and existing output files, and verifies the output hash. It does not connect to or flash the device. The archived project reported byte-for-byte equivalence with the reference output; see [validation](validation.md).

## Português

Localize o site oficial de suporte pelo modelo indicado no aparelho, embalagem ou manual. Pesquise o modelo exato com "firmware download", "firmware recovery" e "MB V09 revision B". Se não localizar a imagem correta, solicite ao suporte a versão de recuperação e o atualizador compatíveis. Não instale arquivos de revisões diferentes ou de procedência desconhecida.

O patch exige a v3.5.17 customizada exata. Não funciona diretamente sobre firmware de fábrica. Faça backup e confirme a recuperação antes de modificar o equipamento. Nenhuma imagem integral de terceiros é distribuída por este projeto.
