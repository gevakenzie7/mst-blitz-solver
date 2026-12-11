import os

# Minimum Spanning Tree Blitz: fastest exact MST solver.
# Reads the single graph file from /input/<id>.in and writes the exact
# MST total weight (or -1 when disconnected) to /output/<id>.out.
# Kruskal with a sort of (weight, u, v) tuples and an iterative
# union-find with path halving + union by size. Exact Python ints
# throughout: weights go up to 2**62 - 1 and the answer past 2**63.

def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    d = list(map(int, data.split()))
    n = d[0]
    m = d[1]

    # Fewer edges than a tree needs: cannot be connected.
    if m < n - 1:
        ans = -1
    else:
        # Triples (u, v, w) start at index 2; build (w, u, v) tuples
        # so the builtin sort orders by weight first.
        edges = list(zip(d[4::3], d[2::3], d[3::3]))
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            if u == v:
                continue
            # find(u) with path halving, inlined
            pu = u
            p = parent[pu]
            while p != pu:
                parent[pu] = parent[p]
                pu = p
                p = parent[pu]
            # find(v) with path halving, inlined
            pv = v
            p = parent[pv]
            while p != pv:
                parent[pv] = parent[p]
                pv = p
                p = parent[pv]
            if pu == pv:
                continue
            # union by size
            if size[pu] < size[pv]:
                pu, pv = pv, pu
            parent[pv] = pu
            size[pu] += size[pv]
            total += w
            taken += 1
            if taken == need:
                break

        ans = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out, "w") as f:
        f.write(str(ans))
        f.write("\n")


main()
