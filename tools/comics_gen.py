#!/usr/bin/env python3
"""用 OpenAI 圖像 API 生成案例漫畫（圖中不含文字）。
用法：python3 tools/comics_gen.py comics/case-075.json [--quality medium] [--only 1,3] [--redo-sheet]
金鑰讀自專案根目錄 openai.key（已列入 .gitignore）或環境變數 OPENAI_API_KEY。
輸出：comics/out/<id>/sheet.png、panel-N.png
"""
import argparse, base64, json, os, ssl, sys, time, uuid, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL = os.environ.get("COMIC_MODEL", "gpt-image-2")

def ctx():
    for f in ("/etc/ssl/cert.pem", "/opt/homebrew/etc/ca-certificates/cert.pem"):
        if os.path.exists(f):
            return ssl.create_default_context(cafile=f)
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ssl.create_default_context()

def key():
    f = os.path.join(ROOT, "openai.key")
    if os.path.exists(f):
        return open(f).read().strip()
    return os.environ["OPENAI_API_KEY"].strip()

USAGE = []
# 費用為「估算」：沿用 gpt-image-1 的公開單價（美元／百萬 token：文字輸入 5、圖片輸入 10、圖片輸出 40）。
# gpt-image-2 的實際單價請以 OpenAI 後台 Usage 為準（2026-11-30 實測 7 張共 US$0.44，可用來校正）。
RATE = {"text_in": 5.0, "img_in": 10.0, "out": 40.0}

def report_usage():
    t_in = i_in = out = 0
    for u in USAGE:
        d = u.get("input_tokens_details") or {}
        t_in += d.get("text_tokens", 0)
        i_in += d.get("image_tokens", 0)
        out += u.get("output_tokens", 0)
        if not d:
            t_in += u.get("input_tokens", 0)
    cost = (t_in * RATE["text_in"] + i_in * RATE["img_in"] + out * RATE["out"]) / 1e6
    print(f"本次呼叫 {len(USAGE)} 次｜文字輸入 {t_in:,}、圖片輸入 {i_in:,}、輸出 {out:,} token｜"
          f"合計 {t_in + i_in + out:,} token｜估算花費 約 US${cost:.3f}（以後台為準）")

def call(url, data, headers, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, data=data, headers=headers)
            with urllib.request.urlopen(req, timeout=300, context=ctx()) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")[:500]
            if e.code in (429, 500, 502, 503) and i < retries - 1:
                time.sleep(10 * (i + 1)); continue
            sys.exit(f"HTTP {e.code}: {body}")
        except Exception as e:
            if i == retries - 1: sys.exit(f"錯誤：{e}")
            time.sleep(5)

def generate(prompt, quality, size):
    body = json.dumps({"model": MODEL, "prompt": prompt, "size": size, "quality": quality, "n": 1}).encode()
    r = call("https://api.openai.com/v1/images/generations", body,
             {"Authorization": f"Bearer {key()}", "Content-Type": "application/json"})
    USAGE.append(r.get("usage") or {})
    return base64.b64decode(r["data"][0]["b64_json"])

def edit(prompt, ref_path, quality, size):
    b = uuid.uuid4().hex
    parts = []
    for name, val in [("model", MODEL), ("prompt", prompt), ("size", size), ("quality", quality), ("n", "1")]:
        parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{val}\r\n'.encode())
    parts.append(f'--{b}\r\nContent-Disposition: form-data; name="image[]"; filename="ref.png"\r\nContent-Type: image/png\r\n\r\n'.encode()
                 + open(ref_path, "rb").read() + b"\r\n")
    parts.append(f"--{b}--\r\n".encode())
    r = call("https://api.openai.com/v1/images/edits", b"".join(parts),
             {"Authorization": f"Bearer {key()}", "Content-Type": f"multipart/form-data; boundary={b}"})
    USAGE.append(r.get("usage") or {})
    return base64.b64decode(r["data"][0]["b64_json"])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("--quality", default="medium")
    ap.add_argument("--size", default="1536x1024"); ap.add_argument("--only", default="")
    ap.add_argument("--redo-sheet", action="store_true")
    a = ap.parse_args()
    spec = json.load(open(a.spec, encoding="utf-8"))
    out = os.path.join(ROOT, "comics", "out", spec["id"]); os.makedirs(out, exist_ok=True)
    sheet = os.path.join(out, "sheet.png")
    if a.redo_sheet or not os.path.exists(sheet):
        print("生成角色設定圖…")
        img = generate(spec["character_sheet"] + " Style: " + spec["style"], a.quality, "1536x1024")
        open(sheet, "wb").write(img)
    only = {int(x) for x in a.only.split(",") if x}
    for i, p in enumerate(spec["panels"], 1):
        if only and i not in only: continue
        print(f"生成第 {i} 格…")
        prompt = ("Use the characters in the reference image (Xiao Li, Lao Chen, Chi-bot) with exactly the same appearance and style. Scene: "
                  + p["prompt"] + " Style: " + spec["style"])
        img = edit(prompt, sheet, a.quality, a.size)
        open(os.path.join(out, f"panel-{i}.png"), "wb").write(img)
    print("完成：", out)
    report_usage()

main()
