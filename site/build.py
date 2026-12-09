"""src/ のページにロゴを差し込んで、site/ 直下に完成版を書き出す。
使い方:  python3 site/build.py
"""
import re, pathlib
HERE = pathlib.Path(__file__).resolve().parent
LOGO = HERE.parent / "brand" / "logo"

def svg(path, cls, label):
    s = (LOGO / path).read_text(encoding="utf-8")
    s = re.sub(r"<\?xml.*?\?>", "", s)
    s = re.sub(r'<svg ([^>]*?)width="[^"]*" height="[^"]*"', r"<svg \1", s, count=1)
    s = re.sub(r'aria-label="[^"]*"', 'aria-label="%s"' % label, s, count=1)
    return s.replace("<svg ", '<svg class="%s" ' % cls, 1)

WORDMARK = svg("wordmark/vision-wordmark-white.svg", "wm", "VISION")
TAGLINE = svg("tagline/vision-tagline-white.svg", "tl", "もっと自分を好きになる。 VISION")

for src in sorted((HERE / "src").glob("*.html")):
    t = src.read_text(encoding="utf-8")
    t = t.replace("{{WORDMARK}}", WORDMARK).replace("{{TAGLINE}}", TAGLINE)
    (HERE / src.name).write_text(t, encoding="utf-8")
    print("built", src.name)
