#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""p-bundle：打印一个 project 本次会载入的文件清单（路径 + 版本 + sha256）。
隔离验收：清单里不允许出现别的 project 目录。

用法：python tools/bundle.py --project manuscript-A
"""
import argparse
from pathlib import Path

from _common import ROOT, load_yaml, sha_file, short, project_dir, rel_to_root


def build_items(pd):
    """返回 [(标签, Path, required, note)]。"""
    py = load_yaml(pd / "paper.yaml")
    venue = py.get("venue", "")
    domain = py.get("domain", "")
    corpus = py.get("corpus", "")
    items = []
    items.append(("规则台账 ledger", ROOT / "rules" / "ledger.yaml", True, ""))
    items.append(("venue 规则包", ROOT / "rules" / "packs" / f"venue-{venue}.yaml", True, f"venue={venue}"))
    items.append(("domain 规则包", ROOT / "rules" / "packs" / f"domain-{domain}.yaml", True, f"domain={domain}"))
    if corpus and corpus != "private":
        items.append(("语料索引", ROOT / "corpus" / corpus / "_index.yaml", True, f"corpus={corpus}"))
        items.append(("采样框", ROOT / "corpus" / "_sampling-frame.yaml", True, "共享"))
    else:
        items.append(("语料（private）", pd / "corpus" / "_index.yaml", False, "private 模式，可选"))

    spec = py.get("spec", "none")
    if spec and spec != "none":
        if "@" in str(spec):
            slug, ver = str(spec).split("@", 1)
            spec_file = ROOT / "specs" / f"{slug}-{ver}.md"
        else:
            spec_file = ROOT / "specs" / f"{spec}.md"
        items.append(("spec（冻结版）", spec_file, True, f"spec={spec}"))

    src = py.get("src")
    if src:
        sp = Path(src)
        if not sp.is_absolute():
            sp = (pd / sp).resolve()
        items.append(("稿件 src", sp, False, "由 paper.yaml 指定"))

    for label, rel in [
        ("state.md", "work/state.md"),
        ("待核事实", "work/待核事实.yaml"),
        ("个人风格档", "work/style-me.yaml"),
        ("任务队列", "work/queue.yaml"),
    ]:
        items.append((label, pd / rel, False, "项目内"))

    zh = py.get("zh")
    if zh:
        zp = Path(zh)
        if not zp.is_absolute():
            zp = (pd / zp).resolve()
        items.append(("中文版（里程碑同步）", zp, False, "可选"))
    return py, items


def main():
    ap = argparse.ArgumentParser(description="p-bundle")
    ap.add_argument("--project", required=True)
    args = ap.parse_args()

    pd = project_dir(args.project)
    py, items = build_items(pd)

    print("=" * 68)
    print("paper-reviewer · 载入清单 (bundle)")
    print("=" * 68)
    print(f"project : {py.get('paper')}   ({rel_to_root(pd)})")
    print(f"rules_lock: {py.get('rules_lock')}   venue={py.get('venue')}  domain={py.get('domain')}  corpus={py.get('corpus')}")
    print(f"spec    : {py.get('spec', 'none')}")
    exc = py.get("exceptions") or {}
    print(f"exceptions: exclude_papers={exc.get('exclude_papers', [])}  rules_off={exc.get('rules_off', [])}")
    print("-" * 68)

    missing = 0
    leak = 0
    loaded = 0
    for label, path, required, note in items:
        path = Path(path)
        exists = path.exists()
        flag = "ok " if exists else ("MIS" if required else "-- ")
        sha = short(sha_file(path)) if exists else "------------"
        if exists:
            loaded += 1
        elif required:
            missing += 1
        # 隔离检查：载入路径不得落在别的 project 目录
        try:
            r = path.resolve().relative_to((ROOT / "projects").resolve())
            if r.parts and r.parts[0] not in (pd.name,):
                leak += 1
                flag = "LEAK"
        except ValueError:
            pass
        print(f"[{flag}] {label:<22} {sha}  {rel_to_root(path)}  {('· ' + note) if note else ''}")

    print("-" * 68)
    print(f"载入文件数: {loaded}/{len(items)}；缺失(必需): {missing}；跨 project 泄漏: {leak}")
    if str(py.get("spec", "none")) == "none":
        print("注意: spec=none → 本次审计仅依据 ledger + packs（报告头须写明“未使用语料规范”）")
    print("=" * 68)
    return 1 if (missing or leak) else 0


if __name__ == "__main__":
    raise SystemExit(main())
