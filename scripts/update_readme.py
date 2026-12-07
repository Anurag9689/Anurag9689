#!/usr/bin/env python3
"""
Auto-syncs bounded sections of Anurag9689/README.md from live single sources of truth:
  1. DexForgeVLA latest GitHub Release (tag, date, binary platforms)
  2. Latest blog posts & series from https://anurag9689.github.io/blog/posts.json
  3. Technical Stack table parsed directly from Anurag_Pandey_Resume.tex

Uses Python 3 standard library only (zero pip dependencies).
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"

DEXFORGE_RELEASE_API = "https://api.github.com/repos/Anurag9689/DexForgeVLA/releases/latest"
BLOG_POSTS_URL = "https://anurag9689.github.io/blog/posts.json"
RESUME_TEX_URL = (
    "https://raw.githubusercontent.com/Anurag9689/anurag9689.github.io/main/Anurag_Pandey_Resume.tex"
)
SITE_BASE = "https://anurag9689.github.io"


def fetch_text(url: str, accept: str | None = None) -> str:
    headers = {"User-Agent": "Anurag9689-Profile-AutoSync/1.0"}
    if accept:
        headers["Accept"] = accept
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def replace_block(content: str, name: str, replacement: str) -> str:
    pattern = re.compile(
        rf"(<!-- AUTO:{name}:START -->\r?\n).*?(\r?\n<!-- AUTO:{name}:END -->)",
        re.DOTALL,
    )
    if not pattern.search(content):
        print(f"[warn] Marker AUTO:{name} not found in README.md", file=sys.stderr)
        return content
    return pattern.sub(lambda m: f"{m.group(1)}{replacement.strip()}{m.group(2)}", content)


def build_dexforge_block() -> str | None:
    try:
        data = json.loads(fetch_text(DEXFORGE_RELEASE_API, accept="application/vnd.github+json"))
    except Exception as exc:
        print(f"[warn] Could not fetch DexForgeVLA release: {exc}", file=sys.stderr)
        return None

    tag = data.get("tag_name") or "latest"
    published = (data.get("published_at") or "")[:10]
    assets = data.get("assets") or []

    platform_bits = []
    for asset in assets:
        name = (asset.get("name") or "").lower()
        size_mb = round((asset.get("size") or 0) / (1024 * 1024))
        if "windows" in name:
            platform_bits.append(f"Windows `{size_mb} MB`")
        elif "linux" in name:
            platform_bits.append(f"Linux `{size_mb} MB`")
        elif "macos" in name or "darwin" in name:
            platform_bits.append(f"macOS `{size_mb} MB`")

    binaries_note = (
        f" ({', '.join(platform_bits)})" if platform_bits else " (Windows, Linux & macOS)"
    )
    date_note = f", {published}" if published else ""

    return (
        f"* [**DexForgeVLA (`{tag}`)**](https://github.com/Anurag9689/DexForgeVLA) — Open-source **28-DoF** "
        f"dexterous manipulation & imitation studio (7-DoF Panda + 18-DoF Shadow Hand + 3-DOF active head gimbal) "
        f"on **4 GB VRAM** with opposing vector-field graspability, evolved `879 KB` EGGROLL tactile reflexes "
        f"(**89.3%** pass across 272 trials), 46 deformable/articulated assets, pluggable `vla_api` SDK/HTTP kit, "
        f"and standalone desktop apps{binaries_note}.  \n"
        f"  → [Download `{tag}`{date_note}](https://github.com/Anurag9689/DexForgeVLA/releases/latest) · "
        f"[Engineering Deep-Dive + 49s Video]({SITE_BASE}/blog/post.html?slug=dexforgevla-deep-dive) · "
        f"[2-Min Glance + Teaser]({SITE_BASE}/blog/post.html?slug=dexforgevla-glance-summary)"
    )


def build_blogs_block() -> str | None:
    try:
        posts = json.loads(fetch_text(BLOG_POSTS_URL))
    except Exception as exc:
        print(f"[warn] Could not fetch blog manifest: {exc}", file=sys.stderr)
        return None

    if not isinstance(posts, list) or not posts:
        return None

    lines = []
    seen_series = set()

    for post in posts:
        series = post.get("series") or ""
        if series:
            if series in seen_series:
                continue
            seen_series.add(series)
            parts = sorted(
                [p for p in posts if p.get("series") == series],
                key=lambda p: p.get("part") or 0,
            )
            first_url = f"{SITE_BASE}/blog/post.html?slug={urllib.parse.quote(parts[0]['slug'])}"
            series_url = f"{SITE_BASE}/blog/index.html?series={urllib.parse.quote(series)}"
            part_links = " · ".join(
                f"[Part {p.get('part')}]({SITE_BASE}/blog/post.html?slug={urllib.parse.quote(p['slug'])})"
                for p in parts
            )
            date_str = post.get("date") or ""
            lines.append(
                f"* [**{series}**]({first_url}) (`{len(parts)}-Part Series` · `{date_str}`) — {part_links} · [Index]({series_url})"
            )
        else:
            slug = post.get("slug", "")
            title = post.get("title", slug)
            url = f"{SITE_BASE}/blog/post.html?slug={urllib.parse.quote(slug)}"
            rt = post.get("readingTime") or ""
            date_str = post.get("date") or ""
            meta = " · ".join(x for x in (rt, date_str) if x)
            meta_str = f" (`{meta}`)" if meta else ""
            lines.append(f"* [**{title}**]({url}){meta_str}")

    return "\n".join(lines[:8])


def clean_latex_text(s: str) -> str:
    return (
        s.replace(r"\&", "&")
        .replace(r"\_", "_")
        .replace(r"\%", "%")
        .strip()
    )


def build_skills_block() -> str | None:
    try:
        tex = fetch_text(RESUME_TEX_URL)
    except Exception as exc:
        print(f"[warn] Could not fetch resume .tex: {exc}", file=sys.stderr)
        return None

    sec_match = re.search(r"\\section\{SKILLS\}(.*?)\\section\{", tex, re.DOTALL)
    if not sec_match:
        print("[warn] Could not find \\section{SKILLS} in resume .tex", file=sys.stderr)
        return None

    skill_rows = re.findall(r"\\textbf\{([^}]+)\}\{:\s*([^}]+)\}", sec_match.group(1))
    if not skill_rows:
        return None

    lines = ["| Area | Technologies |", "| :--- | :--- |"]
    for raw_cat, raw_vals in skill_rows:
        cat = clean_latex_text(raw_cat)
        # Split on commas outside parentheses so AWS (EC2, S3) stays grouped
        items = re.split(r",\s*(?![^()]*\))", clean_latex_text(raw_vals))
        formatted = " · ".join(f"`{item.strip()}`" for item in items if item.strip())
        lines.append(f"| **{cat}** | {formatted} |")

    return "\n".join(lines)


def main():
    readme = README_PATH.read_text(encoding="utf-8")
    updated = readme

    dex = build_dexforge_block()
    if dex:
        updated = replace_block(updated, "DEXFORGE_RELEASE", dex)

    blogs = build_blogs_block()
    if blogs:
        updated = replace_block(updated, "BLOGS", blogs)

    skills = build_skills_block()
    if skills:
        updated = replace_block(updated, "SKILLS", skills)

    if updated != readme:
        README_PATH.write_text(updated, encoding="utf-8")
        print("README.md updated successfully.")
    else:
        print("README.md already up to date.")


if __name__ == "__main__":
    main()
