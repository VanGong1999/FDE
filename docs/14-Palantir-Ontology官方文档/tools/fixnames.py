import json, os, re, collections

idx = json.load(open('en/_index.json'))

def base_of(fn):
    b = fn[:-3]
    m = re.match(r'^(.*)-(\d+)$', b)
    return (m.group(1), int(m.group(2))) if m else (b, 0)

# group disk files by context dir
disk = collections.defaultdict(list)
for dp, _, fns in os.walk('en'):
    if dp == 'en':
        continue
    for fn in fns:
        if fn.endswith('.md'):
            disk[os.path.basename(dp)].append(fn)

canonical = {}          # context -> {base: [canonical names]}
for ctx, fns in disk.items():
    bybase = collections.defaultdict(list)
    for fn in fns:
        bybase[base_of(fn)[0]].append(fn)
    for base, group in bybase.items():
        group.sort(key=lambda f: base_of(f)[1])
        if len(group) == 1:
            canonical.setdefault(ctx, {})[base] = [base + '.md']
        else:
            canonical.setdefault(ctx, {})[base] = [f"{base}-{i}.md" for i in range(len(group))]

# map current file -> canonical file, per context
mapping = {}           # 'ctx/file.md' -> 'ctx/canon.md'
for ctx, bybase in canonical.items():
    for base, names in bybase.items():
        group = sorted([f for f in disk[ctx] if base_of(f)[0] == base],
                       key=lambda f: base_of(f)[1])
        for cur, canon in zip(group, names):
            mapping[f"{ctx}/{cur}"] = f"{ctx}/{canon}"

for old, new in mapping.items():
    if old != new:
        os.rename(os.path.join('en', old), os.path.join('en', new))

# rebuild index file field from url -> canonical name
recs = collections.defaultdict(list)
for r in idx:
    recs[r['context']].append(r)

final = []
for ctx, rs in recs.items():
    bybase = collections.defaultdict(list)
    for r in sorted(rs, key=lambda x: x['url']):
        slug = re.sub(r"[\s_]+", "-",
                      re.sub(r"[^\w\- ]+", "",
                             r['url'].rstrip('/').split('/')[-1].strip().lower())) or 'untitled'
        bybase[slug].append(r)
    for slug, group in bybase.items():
        names = canonical.get(ctx, {}).get(slug)
        if not names:
            raise SystemExit(f"no canonical names for {ctx}/{slug}: {len(group)}")
        assert len(names) == len(group), (ctx, slug, len(names), len(group))
        for r, name in zip(group, names):
            r['file'] = f"{ctx}/{name}"
            final.append(r)

json.dump(final, open('en/_index.json', 'w'), ensure_ascii=False, indent=1)

disk2 = set()
for dp, _, fns in os.walk('en'):
    for fn in fns:
        if fn.endswith('.md'):
            disk2.add(os.path.relpath(os.path.join(dp, fn), 'en'))
idx2 = {r['file'] for r in final}
print("index", len(idx2), "missing", len(idx2 - disk2), "orphans", len(disk2 - idx2))
for x in sorted(disk2 - idx2)[:10]:
    print("  ORPHAN", x)
