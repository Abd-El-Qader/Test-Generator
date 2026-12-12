import random
import sys


# ---------- building blocks ----------
def rand_array(rng, n, lo=1, hi=10):
    return [rng.randint(lo, hi) for _ in range(n)]


def rand_perm(rng, n):
    p = list(range(1, n + 1))
    rng.shuffle(p)
    return p


def rand_string(rng, n, alphabet="ab"):
    return "".join(rng.choice(alphabet) for _ in range(n))


def rand_pairs(rng, n, lo=1, hi=10):  # greedy ordering problems (a_i, b_i)
    return [(rng.randint(lo, hi), rng.randint(lo, hi)) for _ in range(n)]


def rand_intervals(rng, n, lo=1, hi=20):  # interval scheduling
    out = []
    for _ in range(n):
        l = rng.randint(lo, hi)
        out.append((l, rng.randint(l, hi)))
    return out


def rand_tree(rng, n):  # node i attaches to a random earlier node
    return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]


def rand_graph(rng, n, m, lo=1, hi=10):  # undirected, weighted, no self-loops/dupes
    m = min(m, n * (n - 1) // 2)
    edges = set()
    while len(edges) < m:
        u, v = rng.randint(1, n), rng.randint(1, n)
        if u != v:
            edges.add((min(u, v), max(u, v)))
    return [(u, v, rng.randint(lo, hi)) for u, v in edges]


# ---------- the case you must edit per problem ----------
def generate(seed):
    rng = random.Random(seed)  # local RNG → reproducible
    n = rng.randint(1, 6)  # TINY n
    a = rand_array(rng, n, 0, 4)  # TINY values → many ties
    return f"{n}\n{' '.join(map(str, a))}\n"


# for multi test cases
def generate_multi(seed):
    rng = random.Random(seed)
    t = rng.randint(1, 5)
    lines = [str(t)]
    for _ in range(t):
        n = rng.randint(1, 6)
        a = rand_array(rng, n, 0, 4)
        lines += [str(n), " ".join(map(str, a))]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else random.randrange(10**9)
    print(generate(seed), end="")
