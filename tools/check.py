#!/usr/bin/env python3
"""Pengecekan konsistensi repo Learn-Python."""
import os
import re
import sys
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")

SKIP_DIRS = {".git", "node_modules", "dist", ".tox", ".pytest_cache", ".mypy_cache", ".ruff_cache"}


def walk_files(base, exts):
    for dirpath, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for fn in files:
            if any(fn.endswith(e) for e in exts):
                yield os.path.join(dirpath, fn)


def strip_code_blocks(text):
    # Hapus blok kode berpagar (``` ... ```).
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def parse_links(path):
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError):
        return []
    text = strip_code_blocks(text)
    result = []
    for m in LINK_RE.finditer(text):
        url = m.group(1).strip()
        # Buang judul opsional: (url "title")
        if " " in url and not url.startswith("http"):
            # coba pisahkan spasi pertama
            parts = url.split(" ", 1)
            if parts[0].startswith(("http", "./", "../", "/", ".")) or "." in parts[0]:
                url = parts[0]
        url = url.strip("\"'")
        if not url or url.startswith("#"):
            continue
        if url.startswith(("http://", "https://", "mailto:", "tel:")):
            continue
        # buang anchor/query
        url = url.split("#", 1)[0].split("?", 1)[0]
        if not url:
            continue
        url = unquote(url)
        result.append(url)
    return result


def _has_files(directory):
    for _, _, files in os.walk(directory):
        if files:
            return True
    return False


def is_broken(src_file, rel):
    base = os.path.dirname(src_file)
    target = os.path.normpath(os.path.join(base, rel))
    return not os.path.exists(target)


def main():
    errors = []

    # 1. Nama terlarang di src/.
    for path in walk_files(SRC, (".md",)):
        name = os.path.basename(path)
        if name in ("INDEX.md", "README.md", "INTRO.md"):
            errors.append(f"Nama terlarang di src/: {os.path.relpath(path, ROOT)}")
    # juga cek semua file (bukan cuma md) dengan nama terlarang? sesuai prompt: nama file
    for dirpath, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for fn in files:
            if fn in ("INDEX.md", "README.md", "INTRO.md"):
                errors.append(f"Nama terlarang di src/: {os.path.relpath(os.path.join(dirpath, fn), ROOT)}")

    # 2. Folder topik (langsung di bawah src/) harus punya 00INDEX.md.
    if os.path.isdir(SRC):
        for name in sorted(os.listdir(SRC)):
            topic = os.path.join(SRC, name)
            if not os.path.isdir(topic) or name.startswith("."):
                continue
            if not os.path.isfile(os.path.join(topic, "00INDEX.md")):
                errors.append(f"Folder topik tanpa 00INDEX.md: src/{name}")

    # 3. Link relatif rusak di .md (src + root README, dll).
    md_files = list(walk_files(ROOT, (".md",)))
    # batasi scan ke root md dan src; walk_files(ROOT) sudah skip node_modules/dist/cache
    for path in md_files:
        for rel in parse_links(path):
            if is_broken(path, rel):
                errors.append(f"Link rusak: {os.path.relpath(path, ROOT)} -> {rel}")

    # 4. .md materi yang tidak ditautkan dari index topiknya.
    if os.path.isdir(SRC):
        for topic_name in sorted(os.listdir(SRC)):
            topic = os.path.join(SRC, topic_name)
            if not os.path.isdir(topic) or topic_name.startswith("."):
                continue
            index0 = os.path.join(topic, "00INDEX.md")
            if not os.path.isfile(index0):
                continue
            linked = set()
            visited = set()

            def collect(idx_path):
                if idx_path in visited or not os.path.isfile(idx_path):
                    return
                visited.add(idx_path)
                for rel in parse_links(idx_path):
                    target = os.path.normpath(os.path.join(os.path.dirname(idx_path), rel))
                    linked.add(target)
                    if os.path.basename(target) == "00INDEX.md":
                        collect(target)

            collect(index0)

            for dirpath, dirs, files in os.walk(topic):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
                for fn in files:
                    if not fn.endswith(".md"):
                        continue
                    if fn in ("00INDEX.md", "00INTRO.md"):
                        continue
                    full = os.path.join(dirpath, fn)
                    if os.path.normpath(full) not in linked:
                        errors.append(f"MD tidak ditautkan dari index: {os.path.relpath(full, ROOT)}")

    # 5. Kelengkapan modul (FASE 3).
    if os.path.isdir(SRC):
        for dirpath, dirs, files in os.walk(SRC):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
            md_materials = [
                f for f in files
                if f.endswith(".md")
                and f not in ("00INDEX.md", "00INTRO.md")
                and not (os.path.basename(dirpath) == "Project" and f == "LIST.md")
            ]
            # Lewati folder example (isinya konfigurasi/kode, bukan materi)
            if os.path.basename(dirpath) == "example":
                continue
            # Abaikan file LIST.md di Project
            for fn in md_materials:
                if fn == "LIST.md" and os.path.basename(dirpath) == "Project":
                    continue
                stem = fn[:-3]
                full = os.path.join(dirpath, fn)
                rel = os.path.relpath(full, ROOT)
                # Kecualian eksplisit
                if rel == "src/00Basic/Project/LIST.md":
                    continue
                if fn in ("00INDEX.md", "00INTRO.md"):
                    continue
                py_path = os.path.join(dirpath, stem + ".py")
                if os.path.isfile(py_path):
                    continue
                # cari example/
                example_dir = os.path.join(dirpath, "example")
                stem_example = os.path.join(example_dir, stem)
                ok = False
                if os.path.isdir(stem_example) and _has_files(stem_example):
                    ok = True
                elif os.path.isdir(example_dir) and _has_files(example_dir):
                    # izinkan example/ langsung hanya jika satu materi di folder ini
                    if len(md_materials) <= 1:
                        ok = True
                if not ok:
                    errors.append(f"Modul belum lengkap: {rel} (butuh {stem}.py atau example/{stem}/)")

    if errors:
        for e in errors:
            print(e)
        sys.exit(1)
    print("check.py: OK")


if __name__ == "__main__":
    main()
