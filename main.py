import os
import sys


def solve_maze(grid, w, s, e):
    dist = [0] * len(grid)
    D = dist
    D[s] = 1
    D[e] = -1
    fs = [s]
    fe = [e]
    ds = 0
    de = 0
    g = grid
    BIG = 1 << 30
    while fs and fe:
        if len(fs) <= len(fe):
            nxt = []
            ap = nxt.append
            nd = ds + 2
            best = BIG
            wm = w
            for u in fs:
                v = u - 1
                d = D[v]
                if d == 0:
                    if g[v] != 35:
                        D[v] = nd
                        ap(v)
                elif d < 0:
                    t = ds - d
                    if t < best:
                        best = t
                v = u + 1
                d = D[v]
                if d == 0:
                    if g[v] != 35:
                        D[v] = nd
                        ap(v)
                elif d < 0:
                    t = ds - d
                    if t < best:
                        best = t
                v = u - wm
                d = D[v]
                if d == 0:
                    if g[v] != 35:
                        D[v] = nd
                        ap(v)
                elif d < 0:
                    t = ds - d
                    if t < best:
                        best = t
                v = u + wm
                d = D[v]
                if d == 0:
                    if g[v] != 35:
                        D[v] = nd
                        ap(v)
                elif d < 0:
                    t = ds - d
                    if t < best:
                        best = t
            if best != BIG:
                return best
            ds += 1
            fs = nxt
        else:
            nxt = []
            ap = nxt.append
            nd = -de - 2
            best = BIG
            wm = w
            for u in fe:
                v = u - 1
                d = D[v]
                if d == 0:
                    if g[v] != 35:
                        D[v] = nd
                        ap(v)
                elif d > 0:
                    t = de + d
                    if t < best:
                        best = t
                v = u + 1
                d = D[v]
                if d == 0:
                    if g[v] != 35:
                        D[v] = nd
                        ap(v)
                elif d > 0:
                    t = de + d
                    if t < best:
                        best = t
                v = u - wm
                d = D[v]
                if d == 0:
                    if g[v] != 35:
                        D[v] = nd
                        ap(v)
                elif d > 0:
                    t = de + d
                    if t < best:
                        best = t
                v = u + wm
                d = D[v]
                if d == 0:
                    if g[v] != 35:
                        D[v] = nd
                        ap(v)
                elif d > 0:
                    t = de + d
                    if t < best:
                        best = t
            if best != BIG:
                return best
            de += 1
            fe = nxt
    return -1


def main():
    # The harness mounts the case under /input and /output in its sandbox;
    # under its process driver those mounts are stand-in directories named
    # by MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR instead.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    elif len(sys.argv) == 2:
        in_path, out_path = sys.argv[1], None
    else:
        try:
            names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
        except OSError:
            names = []
        if names:
            in_path = os.path.join(in_dir, names[0])
            out_path = os.path.join(out_dir, os.path.splitext(names[0])[0] + ".out")
        else:
            in_path, out_path = None, None

    if in_path is None:
        data = sys.stdin.buffer.read()
    else:
        with open(in_path, "rb") as f:
            data = f.read()

    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    answers = []
    for _ in range(t):
        r, c = lines[idx].split()
        r = int(r)
        c = int(c)
        idx += 1
        w = c + 2
        grid = bytearray(b"#" * ((r + 2) * w))
        s = -1
        e = -1
        base = w + 1
        for row_i in range(r):
            row = lines[idx]
            idx += 1
            grid[base:base + c] = row
            j = row.find(83)  # 'S'
            if j >= 0:
                s = base + j
            j = row.find(69)  # 'E'
            if j >= 0:
                e = base + j
            base += w
        answers.append(str(solve_maze(grid, w, s, e)))

    out = ("\n".join(answers) + "\n").encode()
    if out_path is None:
        sys.stdout.buffer.write(out)
    else:
        try:
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
        except OSError:
            pass
        with open(out_path, "wb") as f:
            f.write(out)


if __name__ == "__main__":
    main()
