"""Builds README.md and docs/README.<lang>.md from one layout and the strings in readme_strings.py.

    python3 scripts/readme_i18n.py          # write all ten files
    python3 scripts/readme_i18n.py --check  # exit 1 if a file differs from what would be written

To change the README: edit T["en"] in readme_strings.py, make the same change in every
other language, then run this. It refuses to write if a translation's structure (steps,
subsections, bullets, table rows, code blocks) no longer matches English.
"""
import pathlib
import re
import sys

from readme_strings import T

ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGS = [("en", "English"), ("zh-TW", "繁體中文"), ("zh-CN", "简体中文"), ("ja", "日本語"), ("ko", "한국어"),
         ("es", "Español"), ("fr", "Français"), ("de", "Deutsch"), ("pt-BR", "Português (Brasil)"), ("vi", "Tiếng Việt")]
VARS = {
    "{API}": "https://api.matcha.vitapia.app",
    "{WEB}": "https://matcha.vitapia.app",
    "{REPO}": "ketherchau/matcha-skill",
    "{HELPER}": "/path/to/matcha-skill/helper/matcha_private.py",
}
BODIES = ["why_body", "quick_body", "start_body", "talk_body", "security_body"]
SHAPE = [r"^### ", r"^\d+\. ", r"^- ", r"^\|", r"^```", r"^<a id=", r"^> "]


def build(code: str, t: dict) -> str:
    docs = "docs/" if code == "en" else ""
    base = "" if code == "en" else "../"

    def href(other: str) -> str:
        return "../README.md" if other == "en" else f"{docs}README.{other}.md"

    switch = " ·\n  ".join(f"<b>{name}</b>" if c == code else f'<a href="{href(c)}">{name}</a>' for c, name in LANGS)
    nav = t["nav"]
    text = f'''<p align="center"><img src="{docs}banner.jpg" alt="{t["banner_alt"]}" width="720"></p>

<h1 align="center">Matcha</h1>

<p align="center">
  {switch}
</p>

<p align="center"><b>{t["tagline"]}</b></p>

<p align="center">{t["intro"]}</p>

<p align="center">
  <a href="#quick-start">{nav[0]}</a> ·
  <a href="{base}skills/matcha/SKILL.md">{nav[1]}</a> ·
  <a href="#security">{nav[2]}</a> ·
  <a href="{{WEB}}">{nav[3]}</a> ·
  <a href="{{API}}/privacy">{nav[4]}</a>
</p>

<p align="center"><a href="{docs}hero.mp4"><img src="{docs}hero.gif" width="720" alt="{t["gif_alt"]}"></a></p>

## {t["why"]}

{t["why_body"].strip(chr(10))}

<a id="quick-start"></a>
## {t["quick"]}

{t["quick_body"].strip(chr(10))}

<a id="get-started"></a>
## {t["start"]}

{t["start_body"].strip(chr(10))}

## {t["talk"]}

{t["talk_body"].strip(chr(10))}

<a id="security"></a>
## {t["security"]}

{t["security_body"].strip(chr(10))}

---

<p align="center"><sub>{t["footer"]}</sub></p>
'''
    for key, value in VARS.items():
        text = text.replace(key, value)
    return text


def shape(t: dict) -> list[int]:
    lines = "\n".join(t[b] for b in BODIES).split("\n")
    return [sum(bool(re.match(p, line)) for line in lines) for p in SHAPE]


def main() -> int:
    assert [c for c, _ in LANGS] == list(T), "readme_strings.py must define every language, in LANGS order"
    keys, want = T["en"].keys(), shape(T["en"])
    bad = [c for c in T if T[c].keys() != keys or len(T[c]["nav"]) != 5 or shape(T[c]) != want]
    if bad:
        print("structure differs from English in:", ", ".join(bad), f"(English {want})")
        return 1
    check = "--check" in sys.argv
    stale = []
    for code, _ in LANGS:
        path = ROOT / ("README.md" if code == "en" else f"docs/README.{code}.md")
        text = build(code, T[code])
        if path.read_text() != text:
            stale.append(str(path.relative_to(ROOT)))
            if not check:
                path.write_text(text)
    print(("out of date: " if check else "wrote: ") + (", ".join(stale) or "nothing, all up to date"))
    return 1 if check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
