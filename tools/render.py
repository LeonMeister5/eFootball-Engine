"""Generate attribute reports or check a checkout with --check."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT / 'data' / (name + '.json')).read_text(encoding='utf8'))

def emit(name, lines):
    path = ROOT / 'attributes' / (name + '.md')
    content = '\n'.join(lines) + '\n'
    if '--check' in sys.argv:
        if path.read_text(encoding='utf8') != content:
            raise ValueError(f'Out of date: {path}')
    else:
        path.write_text(content, encoding='utf8')

labels = dict(hard_threshold='解锁判定', benefit_cap='收益上限', benefit_breakpoint='收益拐点',
              discrete='离散变化', condition='场景条件', interaction='交互', conflict='来源分歧',
              samples='样本', formula='计算')
sources = read('sources')
seen = set()
index = ['# 26 项属性', '', '点击属性查看数值、条件和原始出处。 [版本对照](../docs/VERSION-PATTERN.md)', '',
         '| 属性 | 作用 |', '|---|---|']
for name in read('order'):
    d = read(name)
    assert name == d['id'] and name not in seen
    seen.add(name)
    src = sources[d['source']]
    index.append(f"| [{d['zh']} · {d['en']}]({name}.md) | {d['summary']} |")
    lines = [f"# {d['zh']} · {d['en']}", '', d['summary'], '',
             f"[{src['author']} · {src['version'] or '版本未标明'}]({src['url']}) · [版本对照](../docs/VERSION-PATTERN.md)"]
    if name in ('gk-awareness', 'gk-reflexes'):
        lines += ['', '**6.2 改动**　近射预判和响应已调整。下表为调整前的计时。']
    for title, types in [('关键数值', list(labels)[:4]), ('场景与计算', list(labels)[4:])]:
        rows = []
        for m in d['mechanisms']:
            assert m['type'] in labels
            if m['type'] not in types:
                continue
            assert m['id'].startswith(name+'.') and m['id'] not in seen
            seen.add(m['id'])
            assert m['effect'] and m['input'] and m['evidence']
            if title == '关键数值':
                assert m['values']
            assert all(isinstance(x,(int,float)) for x in m['values'])
            refs = []
            for e in m['evidence']:
                s = sources[e['source']]
                assert s['url'].startswith('https://') and e['section']
                refs.append(f"[{e['section']}]({s['url']})")
            nums = '、'.join(map(str,m['values']))
            field = m['input'] + (f' **{nums}**' if nums else '')
            rows.append(f"| {field} | {labels[m['type']]} | {m['effect']} | {' · '.join(refs)} |")
        if rows:
            lines += ['', '## '+title, '', '| 条件 | 类型 | 效果 | 原文章节 |','|---|---|---|---|', *rows]
    lines += ['', '**待查**　'+d['open_question'], '', '[属性索引](README.md)']
    emit(name,lines)
if len(read('order')) != 26:
    raise ValueError('Expected 26 attributes')
emit('README',index)
print(len(read('order')), 'attributes,',len(seen)-len(read('order')), 'mechanisms')
