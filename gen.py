import random


def factor(is_graph=False, per_line=False):
    def decorator(fn):
        def inner(self, *args, **kwargs):
            data = fn(self, *args, **kwargs)
            head = f"{self.n} {self.m}" if is_graph else f"{self.n}"
            if per_line:  # list of tuples -> one per line
                body = "\n".join(" ".join(map(str, row)) for row in data)
            elif isinstance(data, str):  # strings stay glued together
                body = data
            else:  # flat list -> one line
                body = " ".join(map(str, data))
            return f"{head}\n{body}\n"

        return inner

    return decorator


class Generator:
    def __init__(self, seed, max_n=6):
        self.seed = seed
        self.rng = random.Random(seed)
        self.n = self.rng.randint(1, max_n)
        max_m = self.n * (self.n - 1) // 2
        self.m = self.rng.randint(min(1, max_m), max_m)  # m = 0 when n = 1

    @factor()
    def rand_array(self, l=1, r=10):
        return [self.rng.randint(l, r) for _ in range(self.n)]

    @factor()
    def rand_perm(self):
        p = list(range(1, self.n + 1))
        self.rng.shuffle(p)
        return p

    @factor()
    def rand_string(self, alphabet="ab"):
        return "".join(self.rng.choice(alphabet) for _ in range(self.n))

    @factor(per_line=True)
    def rand_pairs(self, lo=1, hi=10):  # greedy ordering problems (a_i, b_i)
        return [
            (self.rng.randint(lo, hi), self.rng.randint(lo, hi)) for _ in range(self.n)
        ]

    @factor(per_line=True)
    def rand_intervals(self, lo=1, hi=20):  # interval scheduling
        out = []
        for _ in range(self.n):
            l = self.rng.randint(lo, hi)
            out.append((l, self.rng.randint(l, hi)))
        return out

    @factor(per_line=True)
    def rand_tree(self):  # node i attaches to a random earlier node

        edges = [(self.rng.randint(1, i - 1), i) for i in range(2, self.n + 1)]
        perm = list(range(1, self.n + 1))
        self.rng.shuffle(perm)
        self.rng.shuffle(edges)
        for a, b in edges:
            if self.rng.random() < 0.5:
                a, b = b, a
        return [(perm[a], perm[b]) for a, b in edges]

    @factor(is_graph=True, per_line=True)
    def rand_graph(self, lo=1, hi=10):  # undirected, weighted, no self-loops/dupes
        edges = set()
        while len(edges) < self.m:
            u, v = self.rng.randint(1, self.n), self.rng.randint(1, self.n)
            if u != v:
                edges.add((min(u, v), max(u, v)))
        return [(u, v, self.rng.randint(lo, hi)) for u, v in sorted(edges)]
