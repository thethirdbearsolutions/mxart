"""Print/write count tables from manifest.json into README_counts.md fragment (stdout)."""
import collections, json, sys
R = sys.argv[1]; m = json.load(open(R + "/manifest.json"))
def tab(key, rows=None):
    c = collections.Counter(x[key] for x in (rows or m)); l = collections.Counter(x[key] for x in (rows or m) if x["loads"])
    return "\n".join(f"| {k} | {v} | {l[k]} |" for k, v in sorted(c.items(), key=lambda kv: (-kv[1], str(kv[0]))))
grp = lambda x: "negative" if x["subset"].startswith("negative_") else "modern" if x["subset"].startswith("modern_") else "chopin" if x["subset"] == "chopin" else "main"
out = [f"Total MIDI files: {len(m)}; loading in mxart: {sum(x['loads'] for x in m)}; not loading: {sum(not x['loads'] for x in m)}\n"]
c = collections.Counter(grp(x) for x in m); out.append("Groups: " + ", ".join(f"{k} {v}" for k, v in c.items()) + "\n")
out.append("### Per subset\n| subset | files | loads |\n|---|---|---|\n" + tab("subset"))
out.append("\n### Per genre (all groups)\n| genre | files | loads |\n|---|---|---|\n" + tab("genre"))
main = [x for x in m if grp(x) == "main"]
out.append("\n### Per genre (main group only)\n| genre | files | loads |\n|---|---|---|\n" + tab("genre", main))
out.append("\n### Per composer (main group)\n| composer | files | loads |\n|---|---|---|\n" + tab("composer", main))
out.append("\n### Per composer (negative_, modern_, chopin)\n| composer | files | loads |\n|---|---|---|\n" + tab("composer", [x for x in m if grp(x) != "main"]))
out.append("\n### Per licence\n| licence | files | loads |\n|---|---|---|\n" + tab("licence"))
open(R + "/_work/counts.md", "w").write("\n".join(out)); print("\n".join(out))
