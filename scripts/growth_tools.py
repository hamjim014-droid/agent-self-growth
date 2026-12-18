#!/usr/bin/env python3
"""自我养成小工具：算分 / 记台账 / 出复盘清单。零第三方依赖。"""
import argparse, json, os, sys
from datetime import date

CAPS = {"match": 30, "save": 25, "quality": 20, "freq": 15, "easy": 10}

def score(vals, verified=True):
    for k, cap in CAPS.items():
        if not 0 <= vals[k] <= cap:
            sys.exit(f"{k} 须在 0-{cap} 之间，收到 {vals[k]}")
    total = sum(vals.values())
    if not verified:
        total = min(total, 59)
    band = "优先推荐" if total >= 80 else "观察" if total >= 60 else "淘汰"
    return total, band

def cmd_score(a):
    vals = {k: getattr(a, k) for k in CAPS}
    total, band = score(vals, verified=not a.unverified)
    print(json.dumps({"total": total, "band": band, "parts": vals}, ensure_ascii=False))

def load_ledger(path):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return []

def cmd_log(a):
    rows = load_ledger(a.ledger)
    rows.append({"date": str(date.today()), "name": a.name,
                 "action": a.action, "note": a.note})
    with open(a.ledger, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
    print(f"已记台账 {a.ledger}，共 {len(rows)} 条")

def cmd_review(a):
    rows = load_ledger(a.ledger)
    applied = [r for r in rows if r["action"] == "applied"]
    print(f"台账共 {len(rows)} 条，其中应用 {len(applied)} 项：")
    for r in applied:
        print(f"- {r['date']} {r['name']}：{r['note']}")
    print("复盘时逐项判定：保留 / 优化 / 清理（清理等用户确认再删）")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("score", help="100分制算分")
    for k in CAPS:
        s.add_argument(f"--{k}", type=int, required=True)
    s.add_argument("--unverified", action="store_true", help="未核实则封顶59")
    s.set_defaults(fn=cmd_score)
    l = sub.add_parser("log", help="记台账")
    l.add_argument("--name", required=True)
    l.add_argument("--action", required=True,
                   choices=["recommended", "applied", "skipped", "removed"])
    l.add_argument("--note", default="")
    l.add_argument("--ledger", default="growth-ledger.json")
    l.set_defaults(fn=cmd_log)
    r = sub.add_parser("review", help="复盘清单")
    r.add_argument("--ledger", default="growth-ledger.json")
    r.set_defaults(fn=cmd_review)
    a = p.parse_args()
    a.fn(a)

if __name__ == "__main__":
    main()
