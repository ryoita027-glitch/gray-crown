#!/usr/bin/env python3
"""Direct Chromium smoke test for the exact PR106 offline HTML."""
import argparse,json,re,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_launch import launch_chromium
ROOT=Path(__file__).resolve().parents[1]
DEFAULT=ROOT/"dist"/"Graygrow_PR106_20261108_Offline.html"
OUT=ROOT/"artifacts"/"pr106-offline-direct"
KEY="gray-crown-vslice-save-v1"
def ck(ok,msg):
    if not ok: raise AssertionError(msg)
def dismiss(p):
    for _ in range(100):
        if p.locator("#dialogueBox").evaluate("(e)=>e.classList.contains('hidden')"): return
        p.keyboard.press("Enter");p.wait_for_timeout(80)
    raise AssertionError("Dialogue did not close with normal Enter input")
def snap(p):
    return p.evaluate("()=>{const s=GC.State.get();return {map:s.map,x:s.x,y:s.y,stage:s.story.stage,schema:s.schema}}")
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--html",type=Path,default=DEFAULT);ap.add_argument("--require-battle",action="store_true");a=ap.parse_args()
    h=a.html.resolve();ck(h.is_file(),f"Missing {h}")
    ext=re.findall(r"""(?:src|href)\s*=\s*["']https?://[^"']+""",h.read_text(encoding="utf-8"),re.I);ck(not ext,f"External URLs: {ext[:5]}")
    OUT.mkdir(parents=True,exist_ok=True);errors=[];failed=[]
    with sync_playwright() as pw:
        b=launch_chromium(pw);p=b.new_page(viewport={"width":1365,"height":900})
        p.on("pageerror",lambda e:errors.append(str(e)));p.on("requestfailed",lambda r:failed.append(r.url))
        p.goto(h.as_uri(),wait_until="load");p.locator("#titleNewGame").wait_for(state="visible",timeout=15000)
        p.screenshot(path=str(OUT/"01-title.png"),full_page=True);p.locator("#titleNewGame").click();dismiss(p)
        start=snap(p);ck(start["map"]=="village",f"New Game failed: {start}");p.locator("#game").screenshot(path=str(OUT/"02-village.png"))
        p.locator("#btnSave").click();dismiss(p);raw=p.evaluate("(k)=>localStorage.getItem(k)",KEY);ck(bool(raw),"Visible Save failed")
        saved=json.loads(raw);ck(saved.get("schema")==23,"Save schema is not 23")
        pos=(saved["map"],saved["x"],saved["y"],saved["story"]["stage"])
        p.reload(wait_until="load");p.locator("#titleContinue").wait_for(state="visible");ck(not p.locator("#titleContinue").is_disabled(),"Continue disabled after reload")
        p.screenshot(path=str(OUT/"03-title-after-save.png"),full_page=True);p.locator("#titleContinue").click();dismiss(p)
        resumed=snap(p);pos2=(resumed["map"],resumed["x"],resumed["y"],resumed["stage"]);ck(pos==pos2,f"Continue mismatch: {pos} -> {pos2}")
        p.locator("#game").screenshot(path=str(OUT/"04-continued.png"))
        moved=False
        for key in ("ArrowDown","ArrowRight","ArrowUp","ArrowLeft"):
            old=snap(p)
            for _ in range(4):
                p.keyboard.press(key);p.wait_for_timeout(170)
                if not p.locator("#dialogueBox").evaluate("(e)=>e.classList.contains('hidden')"):dismiss(p)
                now=snap(p)
                if (now["x"],now["y"])!=(old["x"],old["y"]):moved=True;break
            if moved:break
        ck(moved,"Keyboard movement did not change player coordinates")
        p.locator("#game").screenshot(path=str(OUT/"05-after-input.png"))
        battle=not p.locator("#battlePanel").evaluate("(e)=>e.classList.contains('hidden')")
        if a.require_battle:ck(battle,"Battle not reached; combat acceptance incomplete")
        ck(not errors,f"JS errors: {errors[:10]}");ck(not failed,f"Failed requests: {failed[:10]}")
        result={"new_game":"PASS","visible_save":"PASS","reload_continue":"PASS","keyboard_movement":"PASS","battle_visible":battle,"battle_acceptance":"PASS" if battle else "NOT_TESTED","errors":errors,"failed_requests":failed,"save_position":pos,"continue_position":pos2,"screenshots":sorted(x.name for x in OUT.glob("*.png"))}
        (OUT/"result.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8");print(json.dumps(result,ensure_ascii=False,indent=2));b.close()
        if not battle:print("Combat not reached: full acceptance is NOT PASS.",file=sys.stderr)
if __name__=="__main__":
    try:main()
    except Exception as e:print(f"PR106 browser test FAIL: {type(e).__name__}: {e}",file=sys.stderr);raise
