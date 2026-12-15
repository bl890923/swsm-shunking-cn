# -*- coding: utf-8 -*-
"""递归审计官网：TDK、JSON-LD、空链接、本地链接、图片、锚点和 404 例外。"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))

def read(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def one(pattern, text, flags=0):
    m = re.search(pattern, text, flags)
    return m.group(1).strip() if m else ""

def local_resolve(base_file, ref):
    ref = ref.split("?")[0].split("#")[0]
    if not ref:
        return None
    return os.path.normpath(os.path.join(os.path.dirname(base_file), ref))

def main():
    html_files = []
    for dirpath, _, names in os.walk(ROOT):
        for name in names:
            if name.endswith(".html"):
                html_files.append(os.path.join(dirpath, name))
    html_files.sort()
    problems = []
    missing = []
    bad_anchors = []
    empty_links = []
    for path in html_files:
        rel = os.path.relpath(path, ROOT)
        text = read(path)
        is_404 = os.path.basename(path) == "404.html"
        if not is_404:
            title = one(r"<title>([\s\S]*?)</title>", text)
            desc = one(r'<meta name="description" content="([\s\S]*?)"', text)
            kw = one(r'<meta name="keywords" content="([\s\S]*?)"', text)
            canonical = one(r'<link rel="canonical" href="([^"]+)"', text)
            ogt = one(r'<meta property="og:title" content="([\s\S]*?)"', text)
            ogd = one(r'<meta property="og:description" content="([\s\S]*?)"', text)
            robots = one(r'<meta name="robots" content="([^"]+)"', text)
            lang = one(r'<html[^>]*lang="([^"]+)"', text)
            h1_count = len(re.findall(r"<h1\b", text))
            lds = re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', text)
            if not (12 <= len(title) <= 120): problems.append(f"{rel}: title长度{len(title)}")
            if not (60 <= len(desc) <= 200): problems.append(f"{rel}: description长度{len(desc)}")
            if not kw: problems.append(f"{rel}: 缺keywords")
            if not canonical: problems.append(f"{rel}: 缺canonical")
            if not ogt or not ogd: problems.append(f"{rel}: 缺OG")
            if "index,follow" not in robots: problems.append(f"{rel}: robots异常")
            if lang.lower() not in ("zh-cn", "zh"): problems.append(f"{rel}: lang异常")
            if h1_count != 1: problems.append(f"{rel}: h1数量{h1_count}")
            if not lds: problems.append(f"{rel}: 缺JSON-LD")
            for ld in lds:
                try: json.loads(ld)
                except Exception as e: problems.append(f"{rel}: JSON-LD错误 {e}")
        for href in re.findall(r'href="([^"]*)"', text):
            h = href.strip()
            if h in ("", "#") or h.startswith("javascript:") or h == "javascript:void(0)":
                empty_links.append(f"{rel}: {h or '(空)'}")
                continue
            if h.startswith(("http://", "https://", "//", "mailto:", "tel:", "data:")):
                continue
            target, _, frag = h.partition("#")
            if target:
                p = local_resolve(path, target)
                if p and not os.path.exists(p):
                    missing.append(f"{rel} -> {h}")
                elif frag and p and p.endswith(".html"):
                    target_text = read(p)
                    if not re.search(r'\sid="%s"' % re.escape(frag), target_text):
                        bad_anchors.append(f"{rel} -> {h}")
            elif frag and not re.search(r'\sid="%s"' % re.escape(frag), text):
                bad_anchors.append(f"{rel} -> #{frag}")
        for src in re.findall(r'(?:src|data-src)="([^"]+)"', text):
            if src.startswith(("http://", "https://", "//", "data:")):
                continue
            p = local_resolve(path, src)
            if p and not os.path.exists(p):
                missing.append(f"{rel} -> {src}")
    print("html files:", len(html_files))
    print("problems:", problems)
    print("missing:", missing)
    print("bad anchors:", bad_anchors)
    print("empty links:", empty_links)
    if problems or missing or bad_anchors or empty_links:
        sys.exit(1)
    print("AUDIT OK")

if __name__ == "__main__":
    main()
