#!/usr/bin/env python3
"""印出某個案例（用 number）的繁中內容摘要，供撰寫漫畫 prompt 時閱讀。
用法：python3 tools/comics_case_brief.py 12"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
n = int(sys.argv[1])
cases = json.load(open(os.path.join(ROOT, 'data', 'cases.json'), encoding='utf-8'))
c = next(x for x in cases if int(x.get('number', 0)) == n)
z = c['i18n']['zh']
print(f"# number={n} id={c['id']}\n# 標題：{z['title']}\n# 分類：{'、'.join(z.get('category', []))}")
def show(k, label):
    v = z.get(k)
    if not v: return
    print(f"\n## {label}")
    if isinstance(v, str): print(v)
    else:
        for i in v:
            print('- ' + (f"{i['name']}：{i['desc']}" if isinstance(i, dict) else str(i)))
for k, l in [('summary','摘要'),('problem_background','問題背景'),('core_problem','核心問題'),('solution','解決方案'),
             ('process','流程'),('features','功能'),('ai_usage','AI 的應用方式'),('tools','工具'),('results','成果'),
             ('value','價值'),('limitations','限制與注意事項'),('status','目前狀態')]:
    show(k, l)
