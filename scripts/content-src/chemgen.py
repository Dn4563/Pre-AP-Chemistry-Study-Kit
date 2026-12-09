# Shared writer for the generated chapters (ch01-02, ch06, ch07). Each chapter file defines:
#   UNIT (content folder), DECKS, A (applied questions), PRACTICE, GUIDE, TREES, WATCH
# and calls write(globals()) under `if __name__ == "__main__"`. Applied questions then go through
# scripts/asks-src/mkasks.py (the same checks as the older chapters). Formulas are typed plainly ("H2SO4")
# and f() turns digits after a letter or ")" into subscripts.
import json, os, random, re, subprocess, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def f(s):
    """H2SO4 -> H₂SO₄; leaves coefficients (2H2O -> 2H₂O) and numbers with a space or digit before them alone."""
    return re.sub(r"(?<=[A-Za-z)])(\d+)", lambda m: m.group(1).translate(SUB), s).replace("*", "·").replace("->", "→")


def cards_md(decks):
    out = []
    for i, (name, intro, secs) in enumerate(decks, 1):
        out += ["# Deck %d: %s" % (i, name), "", "> " + intro, ""]
        for sname, sintro, cards in secs:
            out += ["## " + sname, "", "> " + sintro, "", "| Term | Definition | Hook |", "|---|---|---|"]
            for c in cards:
                t, d, h = (list(c) + [""])[:3]
                out.append("| %s | %s | %s |" % (t, d.replace("|", "\\|"), h.replace("|", "\\|")))
            out.append("")
    return "\n".join(out)


class Seq:
    """Places each right answer at a seeded, evenly spread position."""
    def __init__(self, seed): self.r = random.Random(seed); self.bag = []
    def pos(self):
        if not self.bag: self.bag = [0, 1, 2, 3]; self.r.shuffle(self.bag)
        return self.bag.pop()


def mcq(seq, qid, topic, stem, right, wrongs, exp):
    assert len(wrongs) == 3, qid
    assert len(right) <= max(len(w[0]) for w in wrongs), "%s: right answer is the longest: %s" % (qid, right)
    t = seq.pos(); opts = [w[0] for w in wrongs]; why = [w[1] for w in wrongs]
    opts.insert(t, right); why.insert(t, "")
    return {"id": qid, "type": "mcq", "topic": topic, "stem": stem, "options": opts, "ans": t, "exp": exp, "why": why}


def tf(qid, topic, stem, ans, exp):
    return {"id": qid, "type": "tf", "topic": topic, "stem": stem, "ans": ans, "exp": exp}


def lab(qid, topic, stem, labels, items):
    return {"id": qid, "type": "label", "topic": topic, "stem": stem, "labels": labels,
            "items": [{"t": f(t), "ans": a, "exp": f(e)} for t, a, e in items]}


def frq(qid, topic, title, stem, parts):
    """parts: (prompt, model[, accept list | None[, check groups, check labels]])"""
    out = []
    for i, p in enumerate(parts):
        part = {"k": "abcdefghij"[i], "prompt": f(p[0]), "model": f(p[1])}
        if len(p) > 2 and p[2]: part["accept"] = p[2]
        if len(p) > 3: part["check"], part["checkLabels"] = p[3], p[4]
        out.append(part)
    return {"id": qid, "type": "frq", "topic": topic, "title": f(title), "stem": f(stem), "data": [], "parts": out}


def write(g):
    udir = os.path.join(ROOT, "content", g["UNIT"])
    os.makedirs(udir, exist_ok=True)
    open(os.path.join(udir, "cards.md"), "w").write(cards_md(g["DECKS"]))
    json.dump({"sections": g["PRACTICE"]}, open(os.path.join(udir, "practice.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(g["GUIDE"], open(os.path.join(udir, "guide.json"), "w"), indent=1, ensure_ascii=False)
    open(os.path.join(udir, "trees.md"), "w").write("# Trees\n\n" + "\n".join("```\n%s\n```\n" % t.strip("\n") for t in g["TREES"]))
    open(os.path.join(udir, "watch.md"), "w").write(
        "# Watch out\n\nPlaces where your sources disagree, an answer key looks wrong, or the kit had to fill a gap (VERIFY). Each starts with the deck it belongs to.\n\n"
        + "\n".join("- (deck %d) %s" % w for w in g["WATCH"]) + "\n")
    if not os.path.exists(os.path.join(udir, "scenarios.json")):
        open(os.path.join(udir, "scenarios.json"), "w").write("[]\n")
    n = sum(len(s["questions"]) for s in g["PRACTICE"])
    print(g["UNIT"], "cards.md, practice (%d questions), guide, trees, watch written" % n)
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/asks-src/mkasks.py"), g["__file__"], udir, "--write"], capture_output=True, text=True)
    print(r.stdout.strip())
    if "wrote asks.json" not in r.stdout: sys.exit("asks.json NOT written")
    import cheats; cheats.apply(g["UNIT"])
