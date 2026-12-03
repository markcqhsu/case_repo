#!/usr/bin/env python3
"""檢查 comics/specs/*.json 的格式與基本規則。用法：python3 tools/comics_prompt_check.py [spec.json ...]"""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cases = {int(c['number']): c for c in json.load(open(os.path.join(ROOT, 'data', 'cases.json'), encoding='utf-8'))}
BAD_SCENE = re.compile(r'(?i)\b(caption|label|sign|title|banner|poster|screen)\b[^.]{0,25}\b(reads|says|saying|written|with the (words|text))\b|speech bubble (reads|says|containing the (words|text))')
files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'comics', 'specs', '*.json')))
bad = 0
for f in files:
    name = os.path.basename(f)
    if name.startswith('_'): continue
    errs = []
    try: s = json.load(open(f, encoding='utf-8'))
    except Exception as e: print(f'{name}: JSON 錯誤 {e}'); bad += 1; continue
    n = s.get('number'); c = cases.get(n)
    if not c: errs.append('number 找不到案例')
    else:
        if s.get('id') != c['id']: errs.append(f"id 應為 {c['id']}")
        if name != f'case-{n:03d}.json': errs.append(f'檔名應為 case-{n:03d}.json')
        if s.get('title') != c['i18n']['zh']['title']: errs.append('title 與案例不符')
    if not isinstance(s.get('ai_in_operation'), bool): errs.append('缺 ai_in_operation(bool)')
    P = s.get('panels', [])
    if len(P) != 6: errs.append(f'panels 應為 6 格，實際 {len(P)}')
    for i, p in enumerate(P, 1):
        sc, cap, role = p.get('scene', ''), p.get('caption', ''), p.get('role', '')
        if not role: errs.append(f'第{i}格缺 role')
        if not (250 <= len(sc) <= 1300): errs.append(f'第{i}格 scene 長度 {len(sc)} 不在 250～1300')
        if BAD_SCENE.search(sc): errs.append(f'第{i}格 scene 疑似要求畫出文字')
        if re.search(r'[A-Za-z]{4,}', cap) and not re.search(r'(GV|PDF|Excel|LINE|QR|BOM|OCR|API|ERP|MES|AI|Teams|Word|PPT|PLC|SOP|HTML|GAS|Google|Power|SAP|Copilot|ChatGPT|Gemini|Claude)', cap): errs.append(f'第{i}格 caption 含不明英文')
        if not (8 <= len(cap) <= 70): errs.append(f'第{i}格 caption 長度 {len(cap)} 不在 8～70')
        if not re.search(r'[一-鿿]', cap): errs.append(f'第{i}格 caption 不是中文')
        if s.get('ai_in_operation') is False and re.search(r'\bAI\b|人工智慧', cap): errs.append(f'第{i}格 caption 提到 AI，但 ai_in_operation=false')
    if sum('Ping-zai' in p.get('scene', '') for p in P) < 4: errs.append('瓶仔(Ping-zai) 至少要出現在 4 格')
    if any(re.search(r'(?i)chi-?bot|小查', p.get('scene', '') + p.get('caption', '')) for p in P): errs.append('不可出現小查／Chi-bot')
    if len(s.get('notes', [])) < 3: errs.append('notes 至少 3 條')
    print(f'{name}: ' + ('OK' if not errs else 'X ' + '；'.join(errs)))
    bad += bool(errs)
print('有問題的 spec 數：', bad); sys.exit(1 if bad else 0)
