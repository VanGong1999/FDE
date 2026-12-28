"""Run locally after npm run generate. No network or provider key needed."""
import json, re, hashlib
from pathlib import Path
from mlx_lm import generate, load
from mlx_lm.sample_utils import make_sampler

root = Path(__file__).resolve().parents[1]
graph = json.loads((root / 'public/connections.json').read_text())
nodes = {n['id']: n for n in graph['nodes']}
target = root / 'scripts/community-notes.json'
cache = json.loads(target.read_text()) if target.exists() else {}
model_dir = next((Path.home() / '.cache/huggingface/hub/models--mlx-community--Qwen3-8B-4bit/snapshots').glob('*/model.safetensors')).parent
model = None
notes = {}
for group in graph['communities']:
    ids = group['members'][:6]
    if cache.get(group['id'], {}).get('hashes') == [hashlib.sha256((root.parent / i).read_bytes()).hexdigest() for i in ids]:
        notes[group['id']] = cache[group['id']]
        continue
    texts = [(root.parent / i).read_bytes() for i in ids]
    hashes = [hashlib.sha256(t).hexdigest() for t in texts]
    excerpts = []
    for i, raw in zip(ids, texts):
        lines = re.sub(r'<!--[\s\S]*?-->','',raw.decode()).splitlines()
        excerpt = next((s.strip() for s in lines if len(s.strip())>28 and s.strip()[0] not in '#|!<>[-'), '')
        excerpts.append(nodes[i]['name'] + ' ' + excerpt[:125])
    prompt = '为技术文档导航写一段简体中文导读，指出材料的共同主题和具体关联，建议阅读顺序。严格依据摘录，不增加事实，不输出标题或列表，限定在90字内。材料：\n' + '\n'.join(excerpts)
    if model is None:
        model, tokenizer = load(str(model_dir))
    text = tokenizer.apply_chat_template([{'role':'user','content':prompt}],tokenize=False,add_generation_prompt=True,enable_thinking=False)
    summary = generate(model,tokenizer,prompt=text,max_tokens=180,sampler=make_sampler(temp=0)).strip()
    print(group['name'],summary,flush=True)
    notes[group['id']] = dict(hashes=hashes, sources=ids, summary=summary)
target.write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
