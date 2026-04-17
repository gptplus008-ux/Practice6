# ── copy_delete_files.py ───────────────────────────────────────────────────────
# Copy, move, backup, and safely delete files using shutil and pathlib
# ───────────────────────────────────────────────────────────────────────────────

import os
import shutil
from pathlib import Path

# ── Setup: create a source file and a backup folder ───────────────────────────
SOURCE = Path("source.txt")
BACKUP_DIR = Path("backups")

SOURCE.write_text("Important data line 1\nImportant data line 2\n", encoding="utf-8")
BACKUP_DIR.mkdir(exist_ok=True)

print(f"Source file: {SOURCE} ({SOURCE.stat().st_size} bytes)")

# ── shutil.copy  — copies file content only (no metadata) ─────────────────────
copy1 = BACKUP_DIR / "source_copy.txt"
shutil.copy(SOURCE, copy1)
print(f"\nshutil.copy  → {copy1}")

# ── shutil.copy2 — copies content + timestamps ────────────────────────────────
copy2 = BACKUP_DIR / "source_copy2.txt"
shutil.copy2(SOURCE, copy2)
print(f"shutil.copy2 → {copy2}  (metadata preserved)")

# ── Manual versioned backup with timestamp ────────────────────────────────────
import datetime
timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
versioned = BACKUP_DIR / f"source_{timestamp}.txt"
shutil.copy2(SOURCE, versioned)
print(f"Versioned    → {versioned}")

# ── List backup dir ───────────────────────────────────────────────────────────
print("\nContents of backups/:")
for p in sorted(BACKUP_DIR.iterdir()):
    print(f"  {p.name}")

# ── shutil.move — move (rename) a file ────────────────────────────────────────
moved = Path("moved_source.txt")
shutil.move(str(SOURCE), moved)           # SOURCE no longer exists after this
print(f"\nMoved source → {moved}  |  original exists: {SOURCE.exists()}")

# ── Safe delete with existence check ──────────────────────────────────────────
def safe_delete(path: Path) -> None:
    if path.exists():
        path.unlink()
        print(f"Deleted: {path}")
    else:
        print(f"Skip (not found): {path}")

print()
safe_delete(moved)
safe_delete(SOURCE)           # already gone → shows "skip" message

# ── Remove entire backup directory ────────────────────────────────────────────
shutil.rmtree(BACKUP_DIR)
print(f"Removed directory: {BACKUP_DIR}")

print("\nDone.")