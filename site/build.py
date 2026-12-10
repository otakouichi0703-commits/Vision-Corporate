"""src/ のページにロゴとお知らせ（news.txt）を差し込んで、site/ 直下に完成版を書き出す。
使い方:  python3 site/build.py
"""
import re, html, pathlib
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

def words():
    """正式ロゴのうち、言葉（もっと自分を好きになる。）の部分だけを取り出す。ファーストビューの中央に使う。"""
    s = TAGLINE
    paths = re.findall(r'<path transform="translate\([^)]*\) scale\(0\.0294[^>]*/>', s)
    return ('<svg class="wd" xmlns="http://www.w3.org/2000/svg" viewBox="0 -2 430.08 33" role="img" '
            'aria-label="もっと自分を好きになる。"><g fill="#ffffff">%s</g></svg>' % "".join(paths))

WORDS = words()

def news(limit=3):
    """news.txt を読んで、トップページに出すお知らせ（新しい順に limit 件）を作る。"""
    items = []
    for line in (HERE / "news.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = [x.strip() for x in line.split("|")] + ["", ""]
        date, text, link = html.escape(p[0]), html.escape(p[1]), p[2]
        if link:
            text = '<a href="%s">%s</a>' % (html.escape(link, quote=True), text)
        items.append('<li><time class="en">%s</time><span>%s</span></li>' % (date, text))
    return "".join(items[:limit])

NEWS = news()

# 公開するアドレス。共有したときの画像やタイトルに使う。ドメインが決まったら、ここを直す。
SITE_URL = "https://visioninc.co.jp"

for src in sorted((HERE / "src").glob("*.html")):
    t = src.read_text(encoding="utf-8")
    t = t.replace("{{WORDMARK}}", WORDMARK).replace("{{TAGLINE}}", TAGLINE).replace("{{WORDS}}", WORDS).replace("{{NEWS}}", NEWS).replace("{{SITE_URL}}", SITE_URL)
    (HERE / src.name).write_text(t, encoding="utf-8")
    print("built", src.name)
