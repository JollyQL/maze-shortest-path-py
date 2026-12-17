import os

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
outp = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = next(n for n in os.listdir(inp) if n.endswith(".in"))
with open(os.path.join(inp, name), "rb") as f:
    data = f.read()

answers = []
add_answer = answers.append
for maze in data.rstrip(b"\n").split(b"\n\n"):
    w = maze.find(10) + 1
    if w == 0:
        w = len(maze) + 1
    nw = -w
    # Two copies of the flat grid (stride w, newline bytes act as walls
    # since 10 <= 35). Each side marks its visited cells with '#' (35)
    # in its own copy, so a neighbour check is a single > 35 test and
    # meeting the other side is detected only on discovery.
    ga = bytearray(b"#" * w)
    ga += maze
    ga += b"#" * (w + 2)
    gb = bytearray(ga)
    s = ga.find(83)
    e = ga.find(69)
    ga[s] = 35
    gb[e] = 35
    fa = [s]
    fb = [e]
    da = 0
    db = 0
    found = -1
    while fa and fb:
        if len(fa) <= len(fb):
            da += 1
            nf = []
            ap = nf.append
            for c in fa:
                n = c - 1
                if ga[n] > 35:
                    ga[n] = 35
                    ap(n)
                    if gb[n] == 35:
                        found = da + db
                        break
                n = c + 1
                if ga[n] > 35:
                    ga[n] = 35
                    ap(n)
                    if gb[n] == 35:
                        found = da + db
                        break
                n = c + nw
                if ga[n] > 35:
                    ga[n] = 35
                    ap(n)
                    if gb[n] == 35:
                        found = da + db
                        break
                n = c + w
                if ga[n] > 35:
                    ga[n] = 35
                    ap(n)
                    if gb[n] == 35:
                        found = da + db
                        break
            fa = nf
        else:
            db += 1
            nf = []
            ap = nf.append
            for c in fb:
                n = c - 1
                if gb[n] > 35:
                    gb[n] = 35
                    ap(n)
                    if ga[n] == 35:
                        found = da + db
                        break
                n = c + 1
                if gb[n] > 35:
                    gb[n] = 35
                    ap(n)
                    if ga[n] == 35:
                        found = da + db
                        break
                n = c + nw
                if gb[n] > 35:
                    gb[n] = 35
                    ap(n)
                    if ga[n] == 35:
                        found = da + db
                        break
                n = c + w
                if gb[n] > 35:
                    gb[n] = 35
                    ap(n)
                    if ga[n] == 35:
                        found = da + db
                        break
            fb = nf
        if found >= 0:
            break
    add_answer(str(found))

os.makedirs(outp, exist_ok=True)
with open(os.path.join(outp, name[:-3] + ".out"), "w") as f:
    f.write("\n".join(answers) + "\n")
