from itertools import combinations, product


def main():
    vertices = tuple(range(5))
    edges = tuple(combinations(vertices, 2))
    donors = [k for k in product(range(5), repeat=5) if sum(k) == 4]
    supports = [sum(1 << v for v in vertices if k[v]) for k in donors]
    counts = [tuple(k[u] * k[v] for u, v in edges) for k in donors]
    tests, diamonds, safe = 0, 0, 0
    for graph in range(1 << len(edges)):
        active = [i for i in range(len(edges)) if graph >> i & 1]
        triangles = [set(combinations(t, 2)) for t in combinations(vertices, 3)
                     if all(graph >> edges.index(e) & 1 for e in combinations(t, 2))]
        diamond = any(a & b for a, b in combinations(triangles, 2))
        if diamond:
            diamonds += 1
        else:
            safe += 1
        is_clique = [all(graph >> i & 1
                         for i, (u, v) in enumerate(edges) if s >> u & 1 and s >> v & 1)
                     for s in range(32)]
        for weight in (lambda i: 1, lambda i: 1 + (i * i + i + 3) % 7):
            value = [sum(c[i] * weight(i) for i in active) for c in counts]
            best = [0] * 32
            for s, val in zip(supports, value):
                if is_clique[s]:
                    best[s] = max(best[s], val)
            for v in vertices:
                for s in range(32):
                    if s >> v & 1:
                        best[s] = max(best[s], best[s ^ (1 << v)])
            for s, val in zip(supports, value):
                assert val <= best[s]
                tests += 1
    print("graphs without/with an edge-sharing triangle pair", safe, diamonds)
    print("support-preserving integer clique upper checks", tests)


if __name__ == "__main__":
    main()
