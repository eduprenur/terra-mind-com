"""Blog articles. Each article's source is its design-canvas artboard in src/posts/<key>.dc.html;
this turns it into a static page at /blog/<key>/."""
import os, re
from posts_meta import POSTS
from common import CANVAS_LINKS, STATIC_LINKS, CANVAS_IMG, STATIC_IMG

HERE = os.path.dirname(__file__)

def to_static(key):
    src = open(os.path.join(HERE, "posts", key + ".dc.html"), encoding="utf-8").read()
    title = re.search(r"<title>(.*?)</title>", src, re.S).group(1)
    helmet = re.search(r"<helmet>(.*?)</helmet>", src, re.S).group(1).strip()
    root = re.search(r"</helmet>(.*)</x-dc>", src, re.S).group(1).strip()
    # canvas links and images -> site URLs
    for k, v in CANVAS_LINKS.items():
        root = root.replace(f'href="{v}', f'href="{STATIC_LINKS[k]}')
    for k, v in CANVAS_IMG.items():
        root = root.replace(v, STATIC_IMG[k])
    desc = next(p[5] for p in POSTS if p[0] == key).replace('"', "&quot;")
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{helmet}
</head>
<body>
{root}
</body>
</html>
'''

PAGES = [(f"blog/{p[0]}/index.html", p[0]) for p in POSTS]
