# Minimum Spanning Tree solver — exact, fast Kruskal (Python 3.13, stdlib only).
#
# Reads one graph from the only file in the input directory and writes one
# line (the exact MST total weight, or -1 if disconnected) to the output
# directory. Input/output dirs come from MAKEFUN_INPUT_DIR /
# MAKEFUN_OUTPUT_DIR, falling back to /input and /output. Stdin/stdout are
# never used: in grading stdin is closed and stdout is not read.
#
# Input format: first line "n m", then m lines "u v w" (0-based vertices,
# 0 <= w < 2**62). n in 1..50000, m in 0..100000. Loops and repeated edges
# may occur; weights may be 0; equal weights are common. The answer can
# exceed 2**63, so all arithmetic is exact Python int arithmetic — no
# floats anywhere.
#
# Method: parse the whole file as bytes in one C-speed pass, pack each
# edge into one int (weight in the high bits, then u, then v — n <= 50000
# < 2**16, so (w << 32) | (u << 16) | v sorts exactly like (w, u, v)
# but sorts as plain ints, about twice as fast as sorting tuples), sort,
# then Kruskal with an iterative union-find (path halving + union by
# size, no recursion). Early exit once n-1 edges are taken; a taken count
# below n-1 means disconnected.

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = os.listdir(in_dir)
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]
    in_path = os.path.join(in_dir, in_name)
    if in_name.endswith(".in"):
        out_name = in_name[:-3] + ".out"
    else:
        out_name = in_name + ".out"
    out_path = os.path.join(out_dir, out_name)

    with open(in_path, "rb") as f:
        data = f.read()

    # Header only: "n m\n". A one-vertex graph is connected (answer 0) and
    # an edgeless graph with >1 vertex is disconnected (-1); both are
    # decided without parsing the edge lines at all.
    nl = data.find(b"\n")
    head = data[:nl].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        # One C-speed pass: split into tokens, convert to ints lazily, and
        # pack into (weight, u, v) ints, dropping loops (u == v) which can
        # never join a tree.
        nums = map(int, data.split())
        next(nums)
        next(nums)
        edges = [(w << 32) | (u << 16) | v
                 for u, v, w in zip(nums, nums, nums) if u != v]
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            v = e & 65535
            u = (e >> 16) & 65535
            w = e >> 32
            # Iterative find with path halving.
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            rv = v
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

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
