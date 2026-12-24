# -*- coding: utf-8 -*-
"""扫描「名著简牍·地球科学与环境科学」源稿目录，续编 tools/catalog.json 并追加 README 新卷规模总表。"""
import os, json, re, io
from pypinyin import lazy_pinyin

SRC = r"E:\吴翔\书籍\哲学书\名著简牍\地球科学与环境科学"
ROOT = r"C:\cj\sci"
START = 58                      # 接科学史与科学哲学卷 p001-p035、自然科学卷 p036-p057
TAG = re.compile(r"[\s]*(SY|LY|FY|WY|TS|JG|Y|J|y|@)$")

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

uniq = {}
for it in items:
    key = (it["author"], it["title"])
    old = uniq.get(key)
    if old is None or (old["src"].lower().endswith(".docx") and it["src"].lower().endswith(".md")):
        uniq[key] = it
items = list(uniq.values())

cp = os.path.join(ROOT, "tools", "catalog.json")
old_cat = json.load(io.open(cp, encoding="utf-8"))
old_keys = {(c["author"], c["title"]) for c in old_cat}
dups = [it["label"] for it in items if (it["author"], it["title"]) in old_keys]
items = [it for it in items if (it["author"], it["title"]) not in old_keys]
items.sort(key=lambda it: it["label"])

catalog = []
for i, it in enumerate(items, START):
    py = "".join(lazy_pinyin(it["title"]))[:28]
    py = re.sub(r"[^a-z0-9\-]", "", py)
    py = re.sub(r"-{2,}", "-", py).strip("-") or "book"
    catalog.append({"idx": "p%03d" % i,
                    "dir": "p%03d-%s" % (i, py),
                    "label": it["label"],
                    "author": it["author"] or "（待补）",
                    "title": it["title"],
                    "src": it["src"]})

keep = [c for c in old_cat if int(c["idx"][1:]) < START]
io.open(cp, "w", encoding="utf-8", newline="\n").write(
    json.dumps(keep + catalog, ensure_ascii=False, indent=1))

rows = ["", "## 地球科学与环境科学卷（新增 %d 册）" % len(catalog), "",
        "以「名著简牍·地球科学与环境科学」解析稿为底本（同名 .md/.docx 取 .md），按一册一书蒸馏；卡片格式沿用 RIA++，目录与规模见下表。"
        + ("与既有各卷重复 %d 种，本卷不重复蒸馏。" % len(dups) if dups else ""), "",
        "| # | 书目 | 状态 | 目录 |", "|---|---|---|---|"]
for c in catalog:
    rows.append("| %s | %s | 待蒸馏 | `books/%s/` |" % (c["idx"][1:], c["label"], c["dir"]))
rows.append("")
rp = os.path.join(ROOT, "README.md")
txt = io.open(rp, encoding="utf-8").read()
if "地球科学与环境科学卷（新增" not in txt:
    txt = txt.rstrip("\n") + "\n" + "\n".join(rows) + "\n"
    io.open(rp, "w", encoding="utf-8", newline="\n").write(txt)
print("books=%d start=%d dup_with_old=%d" % (len(catalog), START, len(dups)))
for c in catalog:
    print(c["idx"], c["dir"], "|", c["label"], "|", c["src"])
