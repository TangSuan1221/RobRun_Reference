#!/usr/bin/env python3
# ROB RUN 声望/刑期/通缉 公式反汇编复跑脚本
# 依赖: python -m pip install capstone --target "%TEMP%\cslib"
# 用法: python disasm.py            # 反汇编全部目标函数
#       python disasm.py 0x395E060  # 反汇编单个 RVA

import sys, os, struct

sys.path.insert(0, os.path.join(os.environ.get('TEMP', '/tmp'), 'cslib'))
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DLL = r'D:\SteamLibrary\steamapps\common\Rob Run\GameAssembly.dll'
IMAGE_BASE = 0x180000000

# RVA 索引（来自 out\il2cpp\dump.cs 每行 "// RVA: 0x... "）
TARGETS = {
    'CalculateYearsForRealmSession':   0x395E060,
    'CalculateGrantedYears':           0x395DE40,
    'CalculateRealmAssetsYears':       0x395DFA0,
    'CalculatePrisonEnterTypeYears':   0x29E16D0,
    'PrisonEnterTypeDescription_cctor': 0x40C6170,
    'RobberAuthorityPointsConfigs_cctor': 0x39C2BA0,
    'WantedPointsConfigs_cctor':       0x4B12E50,
    'ImprisonmentYearsConfigs_cctor':  None,   # 需从 dump.cs 查补
}


def load_sections(data):
    e = struct.unpack_from('<I', data, 0x3C)[0]
    nsec = struct.unpack_from('<H', data, e + 6)[0]
    optsz = struct.unpack_from('<H', data, e + 20)[0]
    base = e + 24 + optsz
    secs = []
    for i in range(nsec):
        o = base + i * 40
        name = data[o:o + 8].rstrip(b'\x00').decode('latin1')
        vsize, vaddr, rawsize, rawptr = struct.unpack_from('<IIII', data, o + 8)
        secs.append((name, vaddr, vsize, rawptr, rawsize))
    return secs


def make_rva2off(secs):
    def conv(rva):
        for name, vaddr, vsize, rawptr, rawsize in secs:
            if vaddr <= rva < vaddr + max(vsize, rawsize):
                return rawptr + (rva - vaddr)
        return None
    return conv


def try_float(data, md_ins):
    """若指令是 movss/movsd 且从 rip 相对地址取值，返回 (值, 是否浮点)"""
    op = md_ins.op_str
    if 'rip' not in op:
        return None
    try:
        disp = int(op.split('rip + ')[1].split(']')[0], 16)
    except Exception:
        return None
    tgt = md_ins.address + md_ins.size + disp
    off = RVA2OFF(tgt - IMAGE_BASE)
    if off is None:
        return None
    if md_ins.mnemonic == 'movss':
        return struct.unpack_from('<f', data, off)[0]
    if md_ins.mnemonic == 'movsd':
        return struct.unpack_from('<d', data, off)[0]
    return None


def dump(data, name, rva, md, max_ins=600):
    off = RVA2OFF(rva)
    print('=' * 22, name, 'RVA', hex(rva), 'off', hex(off) if off else 'NOT FOUND')
    if off is None:
        return
    n = 0
    for ins in md.disasm(data[off:off + 0x2000], IMAGE_BASE + rva):
        line = '   %08X  %-7s %s' % (ins.address, ins.mnemonic, ins.op_str)
        if ins.mnemonic in ('movss', 'movsd'):
            v = try_float(data, ins)
            if v is not None:
                line += '      ; FLOAT = %r' % (round(v, 6) if ins.mnemonic == 'movss' else v)
        print(line)
        n += 1
        if ins.mnemonic == 'ret' or n >= max_ins:
            break
    print()


if __name__ == '__main__':
    data = open(DLL, 'rb').read()
    SECS = load_sections(data)
    RVA2OFF = make_rva2off(SECS)
    md = Cs(CS_ARCH_X86, CS_MODE_64)

    if len(sys.argv) > 1:
        arg = sys.argv[1]
        rva = int(arg, 16) if arg.startswith('0x') else TARGETS[arg]
        dump(data, arg, rva, md, max_ins=9999)
    else:
        for name, rva in TARGETS.items():
            if rva:
                dump(data, name, rva, md)
