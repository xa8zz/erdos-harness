from fractions import Fraction as F
from itertools import product


ROOTS = ((F(1, 3), F(1, 2)), (F(2, 5), F(1, 3)), (F(1, 32), F(1, 6)))


def split(word, q):
    tokens, cur, residual = [], [], F(1)
    for name in word:
        cur.append(name)
        residual *= ROOTS[name][0]
        if residual < q:
            tokens.append(tuple(cur))
            cur, residual = [], F(1)
    return tokens, tuple(cur)


def code_weight(q):
    todo = [((), F(1))]
    result = {}
    while todo:
        word, mass = todo.pop()
        if split(word, q)[0]:
            result[word] = mass
        else:
            todo.extend((word + (i,), mass * w) for i, (_, w) in enumerate(ROOTS))
    assert sum(result.values()) == 1
    assert not any(w[:k] in result for w in result for k in range(1, len(w)))
    return result


def check():
    count = 0
    for q in (F(1, 3), F(1, 100), F(1, 427), F(1, 3000)):
        code = code_weight(q)
        for word in product(range(3), repeat=7):
            tokens, tail = split(word, q)
            assert all(t in code for t in tokens)
            assert tuple(i for t in tokens for i in t) + tail == word
            assert F(1, 2) ** len(word) == F(1, 2) ** (sum(map(len, tokens)) + len(tail))
            count += 1
    q, v = F(1, 3000), ROOTS[-1][0]
    for word in code_weight(q / v):
        assert split((2,) + word, q) == ([(2,) + word], ())
    print(f"{count} exact variable-length parses; total mass and shielded token checks passed")


if __name__ == "__main__":
    check()
