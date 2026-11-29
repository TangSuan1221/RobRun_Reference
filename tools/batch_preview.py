# -*- coding: utf-8 -*-
"""batch_preview.py — 为导出目录下每个模型渲染 preview.png（四视图，带贴图取色）。

用法: python -X utf8 tools/batch_preview.py <导出根目录> [尺寸] [并发数]
"""
import os, sys, glob, time
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import preview_obj as PV
from PIL import Image, ImageDraw


def one(args):
    obj, size = args
    out = os.path.join(os.path.dirname(obj), 'preview.png')
    try:
        V, VT, F = PV.load_obj(obj)
        if not V or not F:
            return (obj, 'empty', 0)
        mtl = PV.load_mtl(os.path.splitext(obj)[0] + '.mtl')
        tex = PV.TexCache(mtl)
        views = [('front', 0, 0), ('side', 0, 0), ('top', 0, 0), ('iso', 0.52, 0.68)]
        imgs = [PV.render(V, VT, F, tex, size, m, e, a, False) for m, e, a in views]
        sheet = Image.new('RGB', (size * 2, size * 2), (16, 17, 20))
        for i, im in enumerate(imgs):
            sheet.paste(im, ((i % 2) * size, (i // 2) * size))
        dr = ImageDraw.Draw(sheet)
        for i, (m, e, a) in enumerate(views):
            dr.text(((i % 2) * size + 8, (i // 2) * size + 6), m.upper(), fill=(120, 200, 255))
        dr.text((8, size * 2 - 18), os.path.basename(os.path.dirname(obj)), fill=(230, 230, 120))
        sheet.save(out)
        return (obj, 'ok', len(F))
    except Exception as e:
        return (obj, 'err:' + repr(e)[:80], 0)


def main():
    root = sys.argv[1]
    size = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    # 注意：DSH 沙箱禁止子进程创建命名管道，multiprocessing.Pool 会 PermissionError，
    # 因此这里固定串行执行（procs 参数保留仅为兼容旧调用）。
    objs = sorted(glob.glob(os.path.join(root, '*', '*', '*.obj')))
    print('models:', len(objs), 'size', size, '(串行)', flush=True)
    t0 = time.time()
    ok = err = 0
    for i, o in enumerate(objs):
        obj, st, n = one((o, size))
        if st == 'ok':
            ok += 1
        else:
            err += 1
            print('  !!', st, o, flush=True)
        if (i + 1) % 5 == 0:
            print('  [%d/%d] %.0fs' % (i + 1, len(objs), time.time() - t0), flush=True)
    print('preview done ok=%d err=%d %.0fs' % (ok, err, time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
