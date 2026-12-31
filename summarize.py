import csv

with open("comparison_scored.csv", encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file))

def average(values):
    return sum(values) / len(values)

for model in sorted({r["model"] for r in rows}):
    mine = [r for r in rows if r["model"] == model]
    scored = [r for r in mine if r["score"].strip()]
    print(f"\n{model}  (scored {len(scored)}/{len(mine)})")
    print(f"  speed:  {average([float(r['tokens_per_sec']) for r in mine]):.1f} tokens/sec")
    print(f"  time:   {average([float(r['seconds']) for r in mine]):.1f} s per answer")
    print(f"  memory: {mine[0]['memory_gb']} GB")
    for kind in sorted({r["type"] for r in scored}):
        marks = [int(r["score"]) for r in scored if r["type"] == kind]
        print(f"  {kind}: {sum(marks)}/{2 * len(marks)}")
    if scored:
        total = sum(int(r["score"]) for r in scored)
        print(f"  TOTAL:  {total}/{2 * len(scored)}")