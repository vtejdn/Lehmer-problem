"""Trace references in Sutherland's pinned abc-lean solution export.

Only data are read. This is a graph traversal, with no Lean evaluation or type checking.
Python 3.14 or newer supplies compression.zstd.
"""

from array import array
from collections import Counter, deque
from compression import zstd
from hashlib import file_digest, sha256
from pathlib import Path
import io
import json
import os


HERE = Path(__file__).resolve().parent
MATH = HERE.parents[2]
ROOT = MATH.parent
EXPORT = "abc-solution.ndjson.zst"
SIZE = 3_905_842_393
SHA_ZSTD = "68aeffbba2e54153c1ec980676dec6111e507f605adfb2fcc8906409796b8642"
SHA_PLAIN = "fb00ea29eb203478d20426f1186a111804c7858e67c73b8dc361f705be690d91"
SHA_COMPARATOR = "b51028490c60e92238301b43f4ac57f46147183576b3e1a5f6b7371fa2b65417"
FOCUS = (
    "WittVanishing.Atlas.exists_vanishingChain",
    "WittVanishing.inVanishingRange_of_pow_mul_le",
    "WittVanishing.inVanishingRange_top",
    "WittVanishing.Atlas.VanishingChain",
    "WittVanishing.Atlas.HasLargeMultipliers",
    "WittVanishing.ChartFamily.ClearsPoles",
    "WittVanishing.Atlas.width",
    "WittVanishing.valuesDegreeLE",
    "NumberField.degreeDiscrError",
)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def original(work, name, digest):
    base = MATH / "literature" / "pdf"
    real = base.resolve(strict=True)
    require(not base.is_symlink() and real.is_dir(), "invalid literature root")
    if base.is_junction():
        require(not real.is_relative_to(ROOT), "junction points into checkout")
    else:
        require(real == base, "unexpected literature root")
    group = base / work
    path = group / name
    for part in (group, path):
        require(not part.is_symlink() and not part.is_junction(), "nested link")
    require(path.is_file() and path.resolve(strict=True) == real / work / name, name)
    with path.open("rb") as stream:
        require(file_digest(stream, "sha256").hexdigest() == digest, name)
    return path


class Graph:
    def __init__(self):
        # Positive numbers refer to expression IDs plus one. Negative numbers
        # refer to named constants. Zero leaves an edge unused.
        self.left = array("i", [0])
        self.right = array("i", [0])
        self.third = array("i", [0])
        require(self.left.itemsize >= 4, "32-bit integer storage required")
        self.prefix = array("I", [0])
        self.parts = [None]
        self.decls = {}
        self.names = {}
        self.kinds = Counter()
        self.unsafe = set()

    def parts_of(self, index):
        out = []
        while index:
            out.append(self.parts[index])
            index = self.prefix[index]
        return tuple(reversed(out))

    def name(self, index):
        return ".".join(map(str, self.parts_of(index)))

    def declare(self, kind, entry, roots):
        key = entry["name"]
        require(key not in self.decls and 0 < key < len(self.parts), "declaration ID")
        self.decls[key] = (kind, roots)
        self.kinds[kind] += 1
        parts = self.parts_of(key)
        if all(isinstance(s, str) and "." not in s for s in parts):
            require(parts not in self.names, "duplicate plain name")
            self.names[parts] = key
        if entry.get("isUnsafe") or entry.get("safety", "safe") != "safe":
            self.unsafe.add(key)

    def declaration(self, obj):
        (kind,) = obj
        decl = obj[kind]
        if kind == "inductive":
            # Use one conservative reference set for the whole mutual block.
            # Include all type expressions and each recursor rule body.
            groups = {"types": "ind", "ctors": "ctor", "recs": "rec"}
            require(set(decl) == groups.keys(), "inductive layout")
            entries = [(tag, x) for t, tag in groups.items() for x in decl[t]]
            roots = tuple([x["type"] + 1 for _, x in entries] +
                          [r["rhs"] + 1 for rec in decl["recs"] for r in rec["rules"]])
            for tag, entry in entries:
                self.declare(tag, entry, roots)
            return
        require(kind in {"thm", "def", "opaque", "axiom", "quot"}, kind)
        roots = (decl["type"] + 1,)
        if kind in {"thm", "def", "opaque"}:
            roots += (decl["value"] + 1,)
        self.declare(kind, decl, roots)

    def read(self, path):
        digest = sha256()
        size = 0
        count = 0
        decode = json.JSONDecoder().decode
        left, right, third = self.left, self.right, self.third
        with zstd.open(path, "rb") as raw, io.BufferedReader(raw, 2**20) as stream:
            for line in stream:
                size += len(line)
                if size > SIZE:
                    raise ValueError("uncompressed size exceeded")
                digest.update(line)
                count += 1
                obj = decode(line.decode("utf-8"))
                if count == 1:
                    self.meta = obj["meta"]
                    require(self.meta["format"]["version"] == "3.1.0", "format")
                    require(self.meta["lean"]["version"] == "4.36.0", "Lean release")
                elif "ie" in obj:
                    pos = obj.pop("ie")
                    if pos + 1 != len(left) or len(obj) != 1:
                        raise ValueError(("expression ID or variant", pos))
                    b = c = 0
                    if "app" in obj:
                        e = obj["app"]
                        a, b = e["fn"] + 1, e["arg"] + 1
                    elif "const" in obj:
                        a = -obj["const"]["name"]
                    elif "lam" in obj or "forallE" in obj:
                        e = obj.get("lam") or obj["forallE"]
                        a, b = e["type"] + 1, e["body"] + 1
                    elif "letE" in obj:
                        e = obj["letE"]
                        a, b, c = e["type"] + 1, e["value"] + 1, e["body"] + 1
                    elif "proj" in obj:
                        e = obj["proj"]
                        a, b = e["struct"] + 1, -e["typeName"]
                    elif ("bvar" in obj or "sort" in obj or
                          "natVal" in obj or "strVal" in obj):
                        a = 0
                    else:
                        raise ValueError(("unhandled expression", tuple(obj)))
                    left.append(a)
                    right.append(b)
                    third.append(c)
                elif "in" in obj:
                    key = obj["in"]
                    if "str" in obj:
                        prefix = obj["str"]["pre"]
                        part = obj["str"]["str"]
                    else:
                        prefix = obj["num"]["pre"]
                        part = obj["num"]["i"]
                    require(key == len(self.parts) and 0 <= prefix < key, "name ID")
                    self.prefix.append(prefix)
                    self.parts.append(part)
                elif "il" in obj:
                    # Universe levels have no reference to a constant declaration.
                    continue
                else:
                    self.declaration(obj)
        require(size == SIZE and digest.hexdigest() == SHA_PLAIN, "solution export digest")
        return {"metadata": self.meta, "bytes": size, "lines": count,
                "sha256": digest.hexdigest(), "declaration_kinds": dict(self.kinds),
                "expressions": len(left) - 1}

    def trace(self, roots):
        """One witness path suffices when several declarations use an expression."""
        seen = bytearray(len(self.left))
        left, right, third = self.left, self.right, self.third
        parent = {root: None for root in roots}
        queue = deque(parent)
        while queue:
            source = queue.popleft()
            stack = list(self.decls[source][1])
            while stack:
                item = stack.pop()
                if item < 0:
                    dest = -item
                    if dest not in parent:
                        require(dest in self.decls, "missing constant")
                        parent[dest] = source
                        queue.append(dest)
                elif item and not seen[item]:
                    seen[item] = 1
                    if left[item]:
                        stack.append(left[item])
                    if right[item]:
                        stack.append(right[item])
                    if third[item]:
                        stack.append(third[item])
        return parent

    def summary(self, parent):
        def names_of(kind):
            return sorted(self.name(t) for t in parent if self.decls[t][0] == kind)
        return {"declarations": len(parent), "axioms": names_of("axiom"),
                "quotient_primitives": names_of("quot"),
                "unsafe_or_non_safe": sorted(self.name(t) for t in self.unsafe if t in parent)}

    def find(self, name):
        return self.names.get(tuple(name.split(".")))

    def witness(self, key, parent):
        path = []
        while key is not None:
            path.append(self.name(key))
            key = parent[key]
        return path[::-1]


def main():
    config = json.loads(original("Ser26", "comparator.json", SHA_COMPARATOR).read_bytes())
    allowed = sorted(config["permitted_axioms"])
    require(allowed == ["Classical.choice", "Quot.sound", "propext"], "axiom list")
    names = config["theorem_names"]
    require(len(names) == len(set(names)) == 287, "root list")
    graph = Graph()
    result = graph.read(original("Sut26b", EXPORT, SHA_ZSTD))
    keys = [graph.find(name) for name in names]
    require(None not in keys, "missing target")
    require(all(graph.decls[t][0] == "thm" for t in keys), "target kind")
    parent = graph.trace(keys)
    result["configured_roots"] = len(keys)
    result["reachable"] = graph.summary(parent)
    result["permitted_axioms"] = allowed
    result["focus"] = focus = {}
    for name in FOCUS:
        key = graph.find(name)
        row = {"present": key is not None, "reachable": key in parent}
        focus[name] = row
        if key is not None:
            row["kind"] = graph.decls[key][0]
            row["name_id"] = key
            row["expression_ids"] = [t - 1 for t in graph.decls[key][1]]
            if key in parent:
                row["path"] = graph.witness(key, parent)
            if name in FOCUS[:3]:
                row["closure"] = graph.summary(graph.trace([key]))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    outputs = HERE.parent.parent / "outputs" / HERE.name
    require(outputs.resolve() == outputs, "unexpected output path")
    outputs.mkdir(parents=True, exist_ok=True)
    for folder in (outputs.parent, outputs):
        require(not folder.is_symlink() and not folder.is_junction(), "linked outputs")
    path = outputs / "trace.json"
    temp = outputs / "trace.json.new"
    require(path.resolve() == path and not path.is_symlink(), "linked output")
    with temp.open("x", encoding="utf-8", newline="\n") as out:
        json.dump(result, out, indent=2, ensure_ascii=False)
        out.write("\n")
    os.replace(temp, path)


if __name__ == "__main__":
    main()
