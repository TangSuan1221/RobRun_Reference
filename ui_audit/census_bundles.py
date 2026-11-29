# -*- coding: utf-8 -*-
"""Census every Addressables bundle for UI-bearing object types."""
import sys, os, json, collections, time, traceback
sys.path.insert(0, r'C:\Users\Lenovo\Desktop\robrun\tools\pylib')
import UnityPy

AA = r'D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64'
OUT = r'C:\Users\Lenovo\Desktop\robrun\ui_audit\out'
os.makedirs(OUT, exist_ok=True)

UI_TYPES = {'RectTransform', 'Canvas', 'CanvasRenderer', 'CanvasGroup', 'Image',
            'RawImage', 'Text', 'TextMeshProUGUI', 'Mask', 'RectMask2D',
            'LayoutElement', 'GridLayoutGroup', 'VerticalLayoutGroup',
            'HorizontalLayoutGroup', 'ContentSizeFitter', 'ScrollRect',
            'Button', 'Toggle', 'Slider', 'InputField', 'TMP_InputField',
            'TMP_Dropdown', 'Dropdown', 'Scrollbar', 'AspectRatioFitter'}

files = sorted(f for f in os.listdir(AA) if f.endswith('.bundle'))
only = sys.argv[1] if len(sys.argv) > 1 else None
if only:
    files = [f for f in files if only in f]

result = {}
t0 = time.time()
for i, f in enumerate(files):
    p = os.path.join(AA, f)
    try:
        env = UnityPy.load(p)
        c = collections.Counter()
        for obj in env.objects:
            c[obj.type.name] += 1
        ui = {k: v for k, v in c.items() if k in UI_TYPES}
        result[f] = {'total': sum(c.values()), 'ui': ui,
                     'mb': c.get('MonoBehaviour', 0), 'go': c.get('GameObject', 0)}
        print('[%d/%d] %-70s UI=%d rt=%d canvas=%d' % (
            i + 1, len(files), f[:70], sum(ui.values()),
            c.get('RectTransform', 0), c.get('Canvas', 0)), flush=True)
        env = None
    except Exception as e:
        result[f] = {'error': repr(e)}
        print('[%d/%d] %-70s ERROR %r' % (i + 1, len(files), f[:70], e), flush=True)

with open(os.path.join(OUT, 'census.json'), 'w', encoding='utf-8') as fh:
    json.dump(result, fh, ensure_ascii=False, indent=1)
print('DONE in %.1fs' % (time.time() - t0))
