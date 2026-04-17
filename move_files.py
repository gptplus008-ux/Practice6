# ── move_files.py ──────────────────────────────────────────────────────────────
# Move and copy files between directories; organise by extension
# ───────────────────────────────────────────────────────────────────────────────

import os
import shutil
from pathlib import Path

# ── Build a messy "inbox" folder ──────────────────────────────────────────────
INBOX   = Path("inbox")
ARCHIVE = Path("archive")
INBOX.mkdir(exist_ok=True)

files = {
    "report.pdf":   "PDF content",
    "photo.jpg":    "JPEG content",
    "notes.txt":    "plain text",
    "data.csv":     "col1,col2",
    "script.py":    "print('hi')",
    "banner.jpg":   "another JPEG",
    "summary.txt":  "summary text",
}
for name, content in files.items():
    (INBOX / name).write_text(content)

print("=== Inbox (before) ===")
for p in sorted(INBOX.iterdir()):
    print(f"  {p.name}")

# ── Organise by extension into archive/ext sub-folders ───────────────────────
print("\n=== Moving files by extension ===")
for src in list(INBOX.iterdir()):
    ext     = src.suffix.lstrip(".")            # e.g. "pdf", "jpg"
    dest_dir = ARCHIVE / ext
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / src.name
    shutil.move(str(src), dest)
    print(f"  {src.name:20s} → archive/{ext}/{src.name}")

# ── Show organised tree ───────────────────────────────────────────────────────
print("\n=== Archive (after) ===")
for root, dirs, fnames in os.walk(ARCHIVE):
    level = root.replace(str(ARCHIVE), "").count(os.sep)
    indent = "  " * level
    print(f"{indent}{Path(root).name}/")
    for fname in sorted(fnames):
        print(f"{indent}  {fname}")

# ── Copy a whole folder (shutil.copytree) ────────────────────────────────────
print("\n=== shutil.copytree — copy entire directory tree ===")
BACKUP = Path("archive_backup")
shutil.copytree(ARCHIVE, BACKUP)
print(f"Copied {ARCHIVE} → {BACKUP}")
print(f"Backup .txt files: {list(BACKUP.rglob('*.txt'))}")

# ── Cleanup ────────────────────────────────────────────────────────────────────
shutil.rmtree(INBOX)
shutil.rmtree(ARCHIVE)
shutil.rmtree(BACKUP)
print("\nDone — all temp folders removed.")