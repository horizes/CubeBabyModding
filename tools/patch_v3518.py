#!/usr/bin/env python3
"""Exact revision-B incremental patch: v3.5.17 -> v3.5.18. No flashing."""
import argparse, binascii, hashlib, struct
from pathlib import Path
BASE = '8eb1711459121af7542bb26086a75000124540fe54736c2e01d5dc827c06a309'
TARGET = '928d13cb1961c04006809ab06f6af8cf114f7234b255e95f53148c662fe2a103'
COPY = bytes.fromhex('70b54269184b9a4206d800ee102abceec00a10ee102a00e0002240f211339c1a21d0a14238bf5318104c114d114e40f2ca2e9a4209d2724534bf54f822c055f822c046f822c00132f3e700ee102ab8ee400a80ed050a40f211339a4203d1bff34f8fbff36f8f70bd004044446033c400a402c50000488100')
CHECKS = [('outer',0x100,504344,0x14),('HLKJ',0x100,92,0x15c),('boot',0x410,7408,0x114),('TB20_1',0x4200,4096,0x2214),('TB20_2_empirical',0x3100,16384,0x222c)]
def sha(data):
    return hashlib.sha256(data).hexdigest()
def check(data):
    if len(data) != 504600:
        raise ValueError('Unexpected firmware size')
    for name, start, size, field in CHECKS:
        if binascii.crc_hqx(data[start:start+size],0xffff) != struct.unpack_from('<H',data,field)[0]:
            raise ValueError('CRC mismatch: '+name)
def patch(data):
    if sha(data) != BASE:
        raise ValueError('Wrong input: exact custom v3.5.17 revision B required, not factory firmware. SHA-256: '+sha(data))
    check(data)
    out = bytearray(data)
    out[0x43f88:0x44008] = COPY.ljust(128,b'\0')
    out[0x50de0:0x50de4] = bytes.fromhex('c4f722b3')
    struct.pack_into('<f',out,0x50eb4,785)
    struct.pack_into('<H',out,0x14,binascii.crc_hqx(out[0x100:],0xffff))
    check(out)
    if sha(out) != TARGET:
        raise ValueError('Output hash mismatch; refusing to write')
    return bytes(out)
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    parser.add_argument('output',type=Path)
    args = parser.parse_args()
    try:
        result = patch(args.input.read_bytes())
        with args.output.open('xb') as f:
            f.write(result)
    except (ValueError,OSError) as e:
        parser.exit(1,str(e)+'\n')
    print('Verified SHA-256:',sha(result))
if __name__ == '__main__':
    main()
