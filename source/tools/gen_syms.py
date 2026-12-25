#!/usr/bin/env python3
"""Generates config/tnt.syms.toml from spimdisasm's function list and n64sym's
libultra names (both made from the ROM; see BUILD.txt)."""
import csv, os, re
here = os.path.dirname(os.path.abspath(__file__))
ROM, VRAM, END = 0x1000, 0x8003AD80, 0x800C3310
LIBULTRA = 0x800B3080           # libultra/libaudio run from here to the RSP boot code
SKIP = {'osBbUsbDevGetHandle', 'MusFxBankNumberOfEffects', 'osPiGetCmdQueue'}   # false signature matches
names = {}
for line in open(f'{here}/n64sym_main.txt'):
    a, n = line.split()
    a = int(a, 16)
    if LIBULTRA <= a < END and '_text_' not in n and n not in SKIP:
        names[a] = n
# libultra functions the signature file misses or names by section only
names.update({
    0x800B3620: 'osPfsInitPak', 0x800B3978: '__osMakeMotorData', 0x800B3BFC: 'rmonPrintf',
    0x800B3E70: '__osPackReadData', 0x800B4168: '__osPackEepWriteData', 0x800B4584: '__osPackEepReadData',
    0x800B4610: '__osPfsGetNextPage', 0x800B46E4: 'osPfsReadWriteFile', 0x800B5300: 'osPfsNumFiles',
    0x800B5420: 'osPfsFileState', 0x800B5B30: 'osGbpakReadId', 0x800B5CF0: 'osGbpakGetStatus',
    0x800B6B30: 'osInitialize', 0x800B71E0: 'viMgrMain', 0x800B7450: 'bzero', 0x800B75C0: '__ll_rem',
    0x800B7870: 'osViGetNextFramebuffer', 0x800B7D00: 'bcopy', 0x800B80B0: 'bcmp', 0x800B81D0: 'cosf',
    0x800B84E0: '__osGetCurrFaultedThread', 0x800B9780: 'alMainBusParam', 0x800B9BD0: 'alAuxBusParam',
    0x800BB310: 'guOrthoF', 0x800BB464: 'guOrtho', 0x800BF550: '__osPiGetAccess', 0x800BF594: '__osPiRelAccess',
    0x800BFD30: '__osViGetCurrentContext', 0x800C1B20: 'osPiGetCmdQueue',
})
funcs = sorted(int(r['address'], 16) for r in csv.DictReader(open(f'{here}/main_funcs.csv')))
SPLITS = {0x800BBD04, 0x800BBDB8}   # exceptasm.s: send_mesg, handle_CpU
missing = [f'{a:08X} {n}' for a, n in names.items() if a not in funcs and a not in SPLITS]
starts = sorted({a for a in funcs if a < END} | SPLITS)
used, out = set(), []
out.append(f'[[section]]\nname = ".text"\nrom = 0x{ROM:X}\nvram = 0x{VRAM:X}\nsize = 0x{END - VRAM:X}\n\nfunctions = [')
for a, b in zip(starts, starts[1:] + [END]):
    n = names.get(a, f'func_{a:08X}')
    if n in used:
        n = f'{n}_{a:08X}'
    used.add(n)
    out.append(f'    {{ name = "{n}", vram = 0x{a:08X}, size = 0x{b - a:X} }},')
out.append(']\n')
open(f'{here}/../config/tnt.syms.toml', 'w').write('\n'.join(out))
print(len(starts), 'functions; names not at a function start:', missing)
