import os
from heapq import heapify, heappop, heappush


def solve(data):
    vals = list(map(int, data.split()))
    i = 0
    t = vals[i]
    i += 1
    out = []

    for _ in range(t):
        n = vals[i]
        m = vals[i + 1]
        s = vals[i + 2]
        i += 3
        hubs = vals[i:i + s]
        i += s
        end = i + 3 * m

        if m == 0:
            out.append(f"{s} 0\n")
            i = end
            continue
        if n == 1:
            out.append("1 0\n")
            i = end
            continue
        if s == n:
            out.append(f"{n} 0\n")
            i = end
            continue

        inf = 1 << 62
        adj = [[] for _ in range(n)]
        if n <= 160 and m > 2 * n * n:
            best = [inf] * (n * n)
            for u, v, w in zip(vals[i:end:3], vals[i + 1:end:3], vals[i + 2:end:3]):
                k = u * n + v
                if w < best[k]:
                    best[k] = w
            for u in range(n):
                base = u * n
                a = adj[u]
                for v in range(n):
                    w = best[base + v]
                    if w != inf:
                        a.append(v)
                        a.append(w)
        else:
            for u, v, w in zip(vals[i:end:3], vals[i + 1:end:3], vals[i + 2:end:3]):
                a = adj[u]
                a.append(v)
                a.append(w)
        i = end

        dist = [inf] * n
        heap = hubs[:]
        for h in hubs:
            dist[h] = 0
        heapify(heap)

        pop = heappop
        push = heappush
        cnt = 0
        total = 0
        while heap:
            x = pop(heap)
            u = x & 8191
            d = x >> 13
            if d != dist[u]:
                continue
            cnt += 1
            total += d
            it = iter(adj[u])
            for v in it:
                nd = d + next(it)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)

        out.append(f"{cnt} {total}\n")

    return "".join(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    target = os.path.join(out_dir, name[:-3] + ".out")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(result)


if __name__ == "__main__":
    main()
