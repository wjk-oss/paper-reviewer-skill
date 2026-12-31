#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""共用小工具：路径、YAML、sha256。依赖 PyYAML。"""
import hashlib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def load_yaml(path):
    path = Path(path)
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def sha_file(path):
    path = Path(path)
    if not path.exists() or not path.is_file():
        return None
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def short(value, n=12):
    return value[:n] if value else "-"


def project_dir(arg):
    """接受路径，或 projects/ 下的名字。"""
    p = Path(arg)
    if p.is_dir():
        return p.resolve()
    q = ROOT / "projects" / arg
    if q.is_dir():
        return q.resolve()
    raise SystemExit(f"[x] 找不到 project：{arg}")


def rel_to_root(path):
    path = Path(path).resolve()
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()
