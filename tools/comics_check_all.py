# 全站詳情頁檢查：75 個案例 × 繁／簡／英，檢查有沒有壞圖、錯誤、標題不符。
# 用法：先在專案根目錄開 python3 -m http.server 8765，再跑 python3 tools/comics_check_all.py（需要 playwright 與 Chrome）。
# 結果最後一行 BAD 0 才算通過；「transient-then-ok」是偶發載入失敗、重新載入就成功，不算錯。
import json
from playwright.sync_api import sync_playwright
cases=json.load(open('data/cases.json',encoding='utf-8'))
bad=[];flaky=[]
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True)
    for lang in ['zh','zh-CN','en']:
        ctx=b.new_context(viewport={'width':1280,'height':900})
        ctx.add_init_script(f"localStorage.setItem('caseLibLang','{lang}')")
        pg=ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('response',lambda r:errs.append(f'HTTP {r.status} {r.url}') if r.status>=400 and r.url.startswith('http://localhost') else None)
        pg.goto('http://localhost:8765/index.html?site=intranet'); pg.wait_for_selector('.card-link')
        for c in cases:
            errs.clear()
            pg.evaluate(f"location.hash='#case/{c['id']}'")
            try: pg.wait_for_selector('#detailView:not([hidden])',timeout=3000)
            except Exception: bad.append((lang,c['id'],'detail not shown')); continue
            pg.wait_for_function("document.querySelector('#detailTitle') && document.querySelector('#detailTitle').textContent.trim().length>0",timeout=3000)
            pg.wait_for_timeout(120)
            t=pg.inner_text('#detailTitle').strip()
            if t!=c['i18n'][lang]['title']: bad.append((lang,c['id'],f'title mismatch {t!r}'))
            pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(120)
            broken=pg.evaluate("[...document.querySelectorAll('#detailView img')].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.src)")
            if broken:
                pg.wait_for_timeout(600)
                broken=pg.evaluate("[...document.querySelectorAll('#detailView img')].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.src)")
            if broken:
                ok=pg.evaluate("srcs=>Promise.all(srcs.map(s=>new Promise(r=>{const i=new Image();i.onload=()=>r(true);i.onerror=()=>r(false);i.src=s+'?retry='+Date.now();})))",broken)
                flaky.append((lang,c['id'],broken,ok))
                broken=[b for b,o in zip(broken,ok) if not o]
            if broken: bad.append((lang,c['id'],f'broken img {broken}'))
            if errs: bad.append((lang,c['id'],f'errors {errs[:3]}'))
            pg.evaluate("location.hash=''"); pg.wait_for_selector('#listView:not([hidden])')
        ctx.close()
    b.close()
print('checked',len(cases),'x3'); [print(x) for x in bad]; print('BAD',len(bad)); print('transient-then-ok',flaky)
