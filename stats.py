"""Public repository metrics. Download source as data only, never extract or run it."""
import json
import os
import tarfile
import time
from collections import Counter
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

OWNER = "Samuraiprm"
API = "https://api.github.com"
LANG = {ext: name for name, extensions in {
    "Python": "py pyi", "Go": "go", "JavaScript": "js mjs cjs jsx",
    "TypeScript": "ts tsx", "HTML": "html htm", "CSS": "css scss sass",
    "SQL": "sql", "Shell": "sh bash", "PowerShell": "ps1", "C#": "cs",
    "C": "c h", "C++": "cpp hpp cc", "Rust": "rs", "Java": "java",
    "Vue": "vue", "PHP": "php", "Ruby": "rb", "Kotlin": "kt",
}.items() for ext in extensions.split()}
SKIP = {".venv", "venv", "vendor", "node_modules", "dist", "build", ".next", "coverage", "__pycache__", ".ipynb_checkpoints"}


def fetch(url):
    headers = {"User-Agent": "Samuraiprm-profile"}
    if url.startswith(API + "/") and os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    for attempt in range(3):
        try:
            return urlopen(Request(url, headers=headers), timeout=60)
        except OSError:
            if attempt == 2:
                raise
            time.sleep(3 * (attempt + 1))


def pages(endpoint):
    page = 1
    while True:
        with fetch(f"{API}/{endpoint}?per_page=100&page={page}") as response:
            rows = json.load(response)
        yield from rows
        if len(rows) < 100:
            return
        page += 1


def sources(stream):
    with tarfile.open(fileobj=stream, mode="r|gz") as archive:
        for entry in archive:
            path = Path(entry.name)
            if not entry.isfile() or SKIP.intersection(path.parts) or path.name.endswith((".min.css", ".min.js", ".pb.go")):
                continue
            ext = path.suffix.lower()[1:]
            if ext not in LANG and ext != "ipynb":
                continue
            data = archive.extractfile(entry).read()
            if ext == "ipynb":
                book = json.loads(data)
                language = book.get("metadata", {}).get("kernelspec", {}).get("language", "python").lower()
                language = {"python": "Python", "r": "R", "julia": "Julia"}.get(language, language.title())
                chunks = ["".join(c["source"]).encode() for c in book["cells"] if c["cell_type"] == "code"]
            else:
                language, chunks = LANG[ext], [data]
            if any(chunks):
                yield language, sum(len(c.splitlines()) for c in chunks), sum(map(len, chunks))


def collect():
    totals, sizes = Counter(), Counter()
    for repo in pages(f"users/{OWNER}/repos"):
        name = repo["name"]
        if repo["fork"] or repo["private"] or name.lower() == OWNER.lower():
            continue
        totals["Repositories"] += 1
        if not repo["size"] and not repo.get("pushed_at"):
            continue
        full = f"{OWNER}/{name}"
        branch = quote(repo["default_branch"], safe="/")
        with fetch(f"https://codeload.github.com/{full}/tar.gz/refs/heads/{branch}") as stream:
            for language, lines, count in sources(stream):
                totals["Source files"] += 1
                totals["Source lines"] += lines
                sizes[language] += count
        totals["Project commits"] += sum(1 for _ in pages(f"repos/{full}/commits"))
    totals["Languages"] = len(sizes)
    totals["Source size"] = f"{sizes.total()/1024:.1f} KiB"
    return totals, sizes


def label(x, y, value, color="#ede7fc", size=13, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{escape(str(value))}</text>'


def card(filename, title, body):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="344" height="242" viewBox="0 0 344 242">
<title>{title}</title>
<rect x="3" y="3" width="338" height="236" rx="13" fill="#100c19" stroke="#48305f"/>
<path stroke="#b262ff" stroke-width="3" d="M21 19v13"/>
<g font-family="DejaVu Sans,sans-serif">
<text x="32" y="30" fill="#f3edff" font-size="13" letter-spacing="1.5" font-weight="bold">{title}</text>
<path stroke="#322540" d="M20 43H324"/>
{body}
</g></svg>
'''
    Path(filename).write_text(svg, encoding="utf-8")


def render(totals, sizes):
    assert sizes.total() > 0 and totals["Repositories"] > 0
    body = ""
    for i, key in enumerate(("Repositories", "Project commits", "Languages", "Source lines", "Source files", "Source size")):
        y = 69 + 30*i
        value = totals[key]
        body += label(21, y, key) + label(322, y, f"{value:,}" if isinstance(value, int) else value, "#d8b4fe", 14, "end") + "\n"
    card("statistics.svg", "DEVELOPER STATISTICS", body)
    rows = sizes.most_common()
    if len(rows) > 7:
        rows = rows[:6] + [("Other", sum(v for _, v in rows[6:]))]
    body = ""
    for i, (name, count) in enumerate(rows):
        y, share = 62 + 26*i, count / sizes.total()
        color = ["#c084fc", "#9985ff", "#799fff", "#64cfea", "#ef91d8", "#f5bc80", "#ada1c1"][i]
        body += label(21, y, name) + label(322, y, f"{share:.1%}", color, 12, "end")
        body += f'<rect x="21" y="{y+5}" width="301" height="4" rx="2" fill="#322540"/><rect x="21" y="{y+5}" width="{301*share:.2f}" height="4" rx="2" fill="{color}"/>\n'
    card("languages.svg", "MOST USED LANGUAGES", body)


if __name__ == "__main__":
    metrics, languages = collect()
    print(metrics, languages)
    render(metrics, languages)
