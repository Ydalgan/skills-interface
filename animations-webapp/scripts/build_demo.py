#!/usr/bin/env python3
"""Génère assets/demo.html à partir des blocs de code des fiches references/*.md.

Blocs reconnus : ```html, ```css, ```js, plus ```css demo et ```js demo (réservés à la démo).
Le code testé est donc exactement le code documenté.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCK = re.compile(r"^```(html|css|js)( demo)?\n(.*?)^```$", re.M | re.S)

css, js, demo_js, cards, inits = [], [], [], [], []
for md in sorted((ROOT / "references").glob("[0-9]*-*.md"), key=lambda p: int(p.name.split("-")[0])):
    text = md.read_text(encoding="utf-8")
    title = text.splitlines()[0].lstrip("# ")
    html = ""
    for lang, demo, code in BLOCK.findall(text):
        if lang == "html":
            html = code
        elif lang == "css":
            css.append(f"/* {title} */\n{code}")
        elif demo:
            demo_js.append(code)
        else:
            js.append(f"// {title}\n{code}")
            # Démarrage automatique des init* dont tous les paramètres sont facultatifs
            inits += [f"{n}();" for n in re.findall(r"^function (init\w+)\(root = document", code, re.M)]
    if html:
        cards.append(f'<section class="card"><h2>{title}</h2><div class="stage">{html}</div></section>')

page = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Animations webapp : démo</title>
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 32px 20px; background: #6f675a; color: #fff; font: 16px/1.4 system-ui, sans-serif; }}
main {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(340px, 100%), 1fr)); gap: 16px; max-width: 1160px; margin: auto; }}
.card {{ padding: 18px; border-radius: 16px; background: #5a5347; }}
.card h2 {{ margin: 0; font-size: 15px; }}
.stage {{ display: grid; place-items: center; align-content: center; gap: 12px; min-height: 250px; }}
.replay {{ padding: 4px 12px; border: 1px solid #fff8; border-radius: 99px; background: none; color: #fff; font: inherit; font-size: 13px; cursor: pointer; }}
{chr(10).join(css)}
</style></head><body><main>
{chr(10).join(cards)}
</main><script>
{chr(10).join(js)}
{chr(10).join(inits)}
{chr(10).join(demo_js)}
</script></body></html>
"""
(ROOT / "assets").mkdir(exist_ok=True)
(ROOT / "assets/demo.html").write_text(page, encoding="utf-8")
print(f"{len(cards)} animations, {len(inits)} init automatiques -> assets/demo.html")
