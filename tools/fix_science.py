# -*- coding: utf-8 -*-
"""修复 science 库引用缺陷（三处载体：frontmatter related_skills、pairs-with 行、"与 `x` 配对"行）。

规则：
1) cangjie-kant-kant-* → cangjie-kant-*
2) cangjie-newton-<中文> → 真实 slug；若指向自身则删除
3) 以句子结尾的伪 slug → 从引用中移除，句子补记到 B 段（标记为历史补记）
用法：python tools/fix_science.py [--apply]
"""
import os, io, re, sys, collections

root = r'C:\cj\sci'
apply = '--apply' in sys.argv

NEWTON = {
 '基础结构': 'axiom-definition-system',
 '轨道力学': 'central-force-orbit-inference',
 '经验与统一': 'empirical-phenomena-evidence-chain',
 '模型验证': 'mathematical-model-empirical-fit',
 '动力学': 'motion-laws-operationalization',
 '方法与边界': 'natural-philosophy-metaphysics-boundary',
 '介质与模型': 'resistance-fluid-model-audit',
}
PREF = ('cangjie-whewell-', 'cangjie-oken-', 'oken-')
raw_re = re.compile(r'[a-z0-9\-]+')
fm_re = re.compile(r'^---\r?\n(.*?)\r?\n---\r?\n', re.S)
rel_re = re.compile(r'(related_skills\s*:\s*\[)(.*?)(\])', re.S)
pair_re = re.compile(r'与 `([^`]+)` 配对')
pj_re = re.compile(r'配对Skill：`([^`]+)`')
pw_re = re.compile(r'pairs-with:\s*`?([^`\n]+?)`?(\s*[（(][^）)]*[）)])?\s*$')


def norm(v, nm, notes, stat):
    """把引用值规整为合法 slug；返回 None 表示应删除"""
    if v.startswith('cangjie-kant-kant-'):
        stat['kant'] += 1
        return v.replace('cangjie-kant-kant-', 'cangjie-kant-', 1)
    if raw_re.fullmatch(v):
        return v
    if v.startswith('cangjie-newton-'):
        cn = v[len('cangjie-newton-'):]
        tgt = NEWTON.get(cn)
        if tgt:
            stat['newton'] += 1
        else:
            notes.append(cn); stat['newton_unknown'] += 1
        return tgt
    s = v
    for p in PREF:
        if s.startswith(p):
            s = s[len(p):]; break
    notes.append(s); stat['sentence'] += 1
    return None


files = []
for dp, dn, fn in os.walk(root):
    if '.git' in dp: continue
    if 'SKILL.md' in fn: files.append(os.path.join(dp, 'SKILL.md'))

stat = collections.Counter()
touched = []

for f in files:
    nm = os.path.basename(os.path.dirname(f))
    t = io.open(f, encoding='utf-8').read()
    orig = t
    notes = []

    # 1) frontmatter
    m = fm_re.match(t)
    if m:
        mm = rel_re.search(m.group(1))
        if mm:
            items = [x.strip().strip('"\'') for x in mm.group(2).split(',') if x.strip()]
            new = []
            for it in items:
                v = norm(it, nm, notes, stat)
                if v == nm:
                    stat['self'] += 1; v = None
                if v and v not in new:
                    new.append(v)
            if new != items:
                blk = m.group(1)
                blk2 = blk[:mm.start(2)] + ', '.join(new) + blk[mm.end(2):]
                t = t[:m.start(1)] + blk2 + t[m.end(1):]
                stat['fm_fixed'] += 1

    # 2) 正文两处引用载体
    out = []
    for line in t.split('\n'):
        if 'pairs-with:' in line:
            pm = pw_re.search(line)
            if pm:
                v = norm(pm.group(1).strip(), nm, notes, stat)
                if v is None or v == nm:
                    stat['body_drop'] += 1; continue
                out.append('- pairs-with: `%s`%s' % (v, pm.group(2) or ''))
                continue
        mp = pair_re.search(line)
        if mp:
            v = norm(mp.group(1).strip(), nm, notes, stat)
            if v is None or v == nm:
                stat['pair_drop'] += 1; continue
            out.append(line.replace('`%s`' % mp.group(1), '`%s`' % v))
            continue
        mp = pj_re.search(line)
        if mp:
            v = norm(mp.group(1).strip(), nm, notes, stat)
            if v is None or v == nm:
                stat['pj_drop'] += 1; continue
            out.append(line.replace('`%s`' % mp.group(1), '`%s`' % v))
            continue
        out.append(line)
    t = '\n'.join(out)

    # 3) 句子补记到 B 段
    if notes:
        body = t
        uniq = []
        for s in notes:
            if s[:12] and s[:12] not in body and s[:12] not in ' '.join(uniq):
                uniq.append(s)
        if uniq:
            bi = t.find('## B — 边界')
            if bi >= 0:
                nxt = t.find('\n## ', bi + 5)
                seg = nxt if nxt > 0 else len(t)
                add = ''.join('\n- （历史补记·配对边界）%s' % s for s in uniq)
                t = t[:seg].rstrip('\n') + add + '\n' + t[seg:]
                stat['b_note'] += len(uniq)

    if t != orig:
        touched.append(nm)
        if apply:
            io.open(f, 'w', encoding='utf-8', newline='\n').write(t)

print('mode=%s files=%d touched=%d' % ('APPLY' if apply else 'DRY', len(files), len(touched)))
print(dict(stat))
