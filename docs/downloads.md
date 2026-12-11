# Getting firmware / Como obter o firmware

**Read before flashing. Only Cube Baby Guitar MB V09 revision B is in scope.**

## Official download sources

- [M-VAVE download center](https://www.m-vave.com/download)
- [Cuvave download center](https://www.cuvave.com/appdownload)
- [Official Cube Baby product page](https://www.cuvave.com/product?id=cube-baby)

Look for Cube Baby Guitar, CubeSuite and the update tool appropriate for the model. If the correct historical firmware is unavailable, contact the manufacturer for a revision-B recovery image and instructions. Do not substitute AC, Bass, revision A or a similarly named file. We have not verified a currently downloadable factory image for this exact board revision. An official factory image is **not** the input to the incremental patch.

## Incremental update v3.5.17 -> v3.5.18

Obtain the exact intermediate custom v3.5.17 image from your own existing project backup. It is not supplied by the manufacturer and is not hosted here. This repository does not yet provide the stock-to-custom chain.

Install Python 3, download [patch_v3518.py](../tools/patch_v3518.py), then run:

    python patch_v3518.py input_v3517.up output_v3518.up

The script requires the exact SHA-256 and all five CRCs, refuses wrong input and refuses to overwrite an existing output. It does not connect to the pedal or flash anything. The generated file must match SHA-256 928d13cb1961c04006809ab06f6af8cf114f7234b255e95f53148c662fe2a103.

Input SHA-256: 8eb1711459121af7542bb26086a75000124540fe54736c2e01d5dc827c06a309.

Both hashes and byte-for-byte output were verified using the archived project images. A wrong base was rejected without creating an output.

## Português

Baixe os programas e o firmware de recuperação no site oficial. Confirme o modelo Guitar e a revisão da placa antes de gravar. A versão original de fábrica **não é compatível diretamente** com nosso patch incremental. O patch exige o arquivo customizado v3.5.17 exato, gera localmente a v3.5.18 e confere os hashes e CRCs. Não é um instalador automático nem recupera um dispositivo travado. Faça backup dos presets e confirme a recuperação antes de usar qualquer firmware modificado.

A cadeia completa de patches desde a versão de fábrica ainda não foi publicada. Não redistribuímos os arquivos .up do fabricante ou derivados integrais enquanto a autorização estiver pendente.
