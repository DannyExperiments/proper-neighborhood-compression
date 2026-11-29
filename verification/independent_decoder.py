"""Replay a separately written bounded-bit decoder on every six-vertex graph."""
from itertools import combinations
from pathlib import Path
from functools import lru_cache
from collections import Counter
from tempfile import TemporaryDirectory
import ast

# Load only the supplied encoder and helpers, and skip the packet's census.
module = ast.parse(Path(__file__).with_name('source').joinpath('check.py').read_text())
items = [n for n in module.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))]
env = {}
exec(compile(ast.Module(body=items, type_ignores=[]), '<packet encoder>', 'exec'), env)
counts = Counter()
tags = {'easy': 0, 'first': 1, 'target': 2, 'successor': 3, 'continue': 4}

def serialize(actions, width):
    if actions[0] == 'easy':
        actions = [actions]
    fields = []
    for tag, *args in actions:
        fields.append(format(tags[tag], '03b'))
        if tag in ('successor', 'continue'):
            neg, reverse, *point = args
            fields.append(format(neg, f'0{width}b'))
            fields.append('0' if reverse is None else '1')
            if reverse is not None:
                fields.append(format(reverse, f'0{width}b'))
            args = point
        for index in args:
            fields.append(format(index, f'0{width}b'))
    return ''.join(fields)

def make_decoder(out, closed, cap):
    width = cap.bit_length()
    @lru_cache(None)
    def packing(core):
        used, ordered = 0, []
        for v, base in enumerate(out):
            remainder = base & ~core
            if base & core == core and remainder and not remainder & used:
                used |= remainder
                ordered.append(v)
        return ordered

    def select(mask, k):
        while k:
            mask &= mask - 1
            k -= 1
        if not mask: raise ValueError
        return (mask & -mask).bit_length()-1

    def decode(positive, negatives, stream):
        cursor = 0
        def read(size):
            nonlocal cursor
            if cursor + size > len(stream): raise ValueError
            cursor += size
            return int(stream[cursor-size:cursor], 2)
        core = positive
        for _ in range(cap+1):
            op = read(3)
            if op == 0: return closed[select(out[select(positive,0)], read(width))]
            if op == 2: return closed[select(core,read(width))]
            group = packing(core)
            if op == 1: return closed[group[0]]
            m = select(negatives, read(width))
            if read(1): v = select(out[m] & ~(1<<m),read(width))
            else: v, = [v for v in group if (out[v] & ~core) & (1<<m)]
            if op == 3: return closed[group[group.index(v)+1]]
            if op != 4: raise ValueError
            a = select(out[v] & ~core,read(width)); core |= 1<<a
        raise ValueError
    return decode

def mask(s): return sum(1<<v for v in s)

if __name__=='__main__':
    # Every graph/center with three masks that include both signs and empty samples.
    for graph,(vertices,N,O) in enumerate(env['graphs'](6)):
        t, encode, _ = env['scheme'](vertices,N,O)
        out, closed = list(map(mask,O)),list(map(mask,N))
        cap=t+1; width=cap.bit_length()
        decode=make_decoder(out,closed,cap)
        for c in vertices:
            for subset in (0,63,(graph+11*c)%64):
                p=frozenset(v for v in vertices if subset>>v&1 and v in N[c])
                m=frozenset(v for v in vertices if subset>>v&1 and v not in N[c])
                pos,neg,actions=encode(p,m,c); bits=serialize(actions,width)
                assert len(pos)+len(neg)<=cap and pos<=p and set(neg)<=m
                assert len(bits)<=(cap+1)*(4+3*width)
                got=decode(mask(pos),mask(neg),bits)
                assert got in closed and got&mask(p)==mask(p) and not got&mask(m)
                counts['replays']+=1
        counts['graphs']+=1
    assert counts=={'graphs':32768,'replays':589824}
    print(dict(counts))
