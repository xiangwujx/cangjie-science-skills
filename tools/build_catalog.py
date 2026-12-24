# -*- coding: utf-8 -*-
"""扫描源稿目录，生成 tools/catalog.json 与 README 的新增卷规模总表。"""
import os, json, re, io
from pypinyin import lazy_pinyin

SRC = r"E:\吴翔\书籍\哲学书\名著简牍\科学史与科学哲学"
ROOT = r"C:\cj\sci"
TAG = re.compile(r"[\s]*(SY|LY|FY|WY|TS|JG|Y|J|@)$")

bases = {}
for fn in os.listdir(SRC):
    stem, ext = os.path.splitext(fn)
    if ext.lower() not in (".md", ".docx"):
        continue
    bases.setdefault(stem, {})[ext.lower()] = fn

items = []
for stem, exts in bases.items():
    fn = exts.get(".md") or exts.get(".docx")
    label = stem.strip()
    for _ in range(2):
        label = TAG.sub("", label).strip()
    m = re.match(r"^(.*?)《(.+?)》$", label)
    if m:
        author, title = m.group(1).strip(), m.group(2).strip()
    else:
        author, title = "", label
    items.append({"label": label, "author": author, "title": title, "src": fn})

# 同书去重：以（作者, 书名）为键，.md 优先
uniq = {}
for it in items:
    key = (it["author"], it["title"])
    old = uniq.get(key)
    if old is None or (old["src"].lower().endswith(".docx") and it["src"].lower().endswith(".md")):
        uniq[key] = it
items = list(uniq.values())

def sortkey(it):
    return it["label"]

items.sort(key=sortkey)

catalog = []
for i, it in enumerate(items, 1):
    py = "".join(lazy_pinyin(it["title"]))[:24].strip("-")
    py = re.sub(r"[^a-z0-9\-]", "", py) or "book"
    catalog.append({"idx": "p%03d" % i,
                    "dir": "p%03d-%s" % (i, py),
                    "label": it["label"],
                    "author": it["author"] or "（待补）",
                    "title": it["title"],
                    "src": it["src"]})

io.open(os.path.join(ROOT, "tools", "catalog.json"), "w", encoding="utf-8", newline="\n").write(
    json.dumps(catalog, ensure_ascii=False, indent=1))

rows = ["", "## 科学史与科学哲学卷（新增 %d 册）" % len(catalog), "",
        "以「名著简牍·科学史与科学哲学」解析稿为底本（同名 .md/.docx 取 .md），按一册一书蒸馏；卡片格式沿用 RIA++，目录与规模见下表。", "",
        "| # | 书目 | 状态 | 目录 |", "|---|---|---|---|"]
for c in catalog:
    rows.append("| %s | %s | 待蒸馏 | `books/%s/` |" % (c["idx"][1:], c["label"], c["dir"]))
rows.append("")
rp = os.path.join(ROOT, "README.md")
txt = io.open(rp, encoding="utf-8").read()
if "科学史与科学哲学卷（新增" not in txt:
    txt = txt.rstrip("\n") + "\n" + "\n".join(rows) + "\n"
    io.open(rp, "w", encoding="utf-8", newline="\n").write(txt)
print("catalog", len(catalog))
for c in catalog:
    print(c["idx"], c["dir"], "|", c["label"], "|", c["src"])
