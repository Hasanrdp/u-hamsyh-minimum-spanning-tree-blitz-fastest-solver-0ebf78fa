import os
from operator import itemgetter

# Minimum spanning tree, Kruskal. Reads /input/<id>.in, writes /output/<id>.out.
# n up to 50000, m up to 100000, weights 0 .. 2**62 - 1, answer may pass 2**63.

inp = sorted(os.listdir("/input"))[0]
with open("/input/" + inp, "rb") as f:
    data = f.read()

it = map(int, data.split())
n = next(it)
m = next(it)

if n == 1:
    ans = 0
else:
    # (u, v, w) triples straight off the lazy int stream; sort by weight only.
    edges = list(zip(it, it, it))
    edges.sort(key=itemgetter(2))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for u, v, w in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1

os.makedirs("/output", exist_ok=True)
cid = inp[: inp.rfind(".")]
with open("/output/" + cid + ".out", "w") as f:
    f.write(str(ans) + "\n")
