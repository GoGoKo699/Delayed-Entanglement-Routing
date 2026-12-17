"""Validate relative reader links and exactly 30 unique milestone headings."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
count=0
for p in [*ROOT.rglob("*.md"),ROOT/"llms.txt"]:
    if ".git" in p.parts:
        continue
    for target in re.findall(r"\]\(([^)]+)\)",p.read_text()):
        target=target.split("#",1)[0].strip()
        if not target or re.match(r"^(?:https?://|mailto:)",target):
            continue
        assert (p.parent/target).exists(),f"{p.relative_to(ROOT)}: missing {target}"
        count+=1
milestones=(ROOT/"learning/milestones.md").read_text()
ids=re.findall(r"^#{2,4}\s+(M\d\d)\b",milestones,re.M)
assert ids==[f"M{i:02d}" for i in range(1,31)],ids
print(f"PASS: {count} local link destinations; M01 through M30 exactly once in order.")
